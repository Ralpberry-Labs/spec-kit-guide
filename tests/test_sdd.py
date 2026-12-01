import io
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from sdd import cli  # noqa: E402

SPEC = """# Spec
- **FR-001**: Do A.
- **FR-002**: Do B.
- **NFR-001**: Fast.
- **AC-001** (FR-001): Given x when y then z.
- **AC-002** (FR-002, FR-001): Given x when y then z.
"""
PLAN = "# Plan\nFR-001 handled by module a. FR-002 by b.\n"
TASKS = """# Tasks
- [x] T001 [FR-001] Setup
- [ ] T002 [P] [FR-002] Build B (depends: T001)
- [ ] T003 [NFR-001] Load test (depends: T001, T002)
"""


def make_feature(tmp: Path, spec=SPEC, plan=PLAN, tasks=TASKS) -> Path:
    f = tmp / "001-x"
    f.mkdir()
    if spec is not None:
        (f / "spec.md").write_text(spec)
    if plan is not None:
        (f / "plan.md").write_text(plan)
    if tasks is not None:
        (f / "tasks.md").write_text(tasks)
    return f


class ParseTests(unittest.TestCase):
    def test_requirements_and_acceptance(self):
        self.assertEqual(list(cli.parse_requirements(SPEC)), ["FR-001", "FR-002", "NFR-001"])
        self.assertEqual(cli.parse_acceptance(SPEC), {"AC-001": ["FR-001"], "AC-002": ["FR-002", "FR-001"]})

    def test_tasks(self):
        tasks = cli.parse_tasks(TASKS)
        self.assertEqual([t.id for t in tasks], ["T001", "T002", "T003"])
        self.assertTrue(tasks[0].done)
        self.assertTrue(tasks[1].parallel)
        self.assertEqual(tasks[2].depends, ["T001", "T002"])
        self.assertEqual(tasks[1].reqs, ["FR-002"])

    def test_ready_tasks(self):
        ready = cli.ready_tasks(cli.parse_tasks(TASKS))
        self.assertEqual([t.id for t in ready], ["T002"])

    def test_cycle_detection(self):
        tasks = cli.parse_tasks("- [ ] T001 a (depends: T002)\n- [ ] T002 b (depends: T001)\n")
        self.assertEqual(cli.find_cycle(tasks), ["T001", "T002", "T001"])
        self.assertIsNone(cli.find_cycle(cli.parse_tasks(TASKS)))

    def test_slugify(self):
        self.assertEqual(cli.slugify("Link Shortener v2!"), "link-shortener-v2")
        with self.assertRaises(ValueError):
            cli.slugify("!!!")


class CheckTests(unittest.TestCase):
    def test_valid_feature(self):
        with tempfile.TemporaryDirectory() as tmp:
            rep = cli.check_feature(make_feature(Path(tmp)))
            self.assertTrue(rep.ok, rep.errors)
            self.assertEqual(rep.warnings, [])

    def test_uncovered_requirement_and_unknown_refs(self):
        tasks = "- [ ] T001 [FR-001, FR-009] A\n- [ ] T001 dup (depends: T777)\n"
        with tempfile.TemporaryDirectory() as tmp:
            rep = cli.check_feature(make_feature(Path(tmp), tasks=tasks))
            joined = "\n".join(rep.errors)
            self.assertIn("FR-009", joined)
            self.assertIn("duplicate task id T001", joined)
            self.assertIn("unknown task T777", joined)
            self.assertIn("FR-002 is not covered", joined)
            self.assertIn("NFR-001 is not covered", joined)

    def test_clarification_markers(self):
        spec = SPEC + "\nWho can delete? [NEEDS CLARIFICATION: admins only?]\n"
        with tempfile.TemporaryDirectory() as tmp:
            f = make_feature(Path(tmp), spec=spec)
            self.assertTrue(cli.check_feature(f, stage="spec").ok)
            self.assertFalse(cli.check_feature(f).ok)

    def test_placeholders_and_missing_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = make_feature(Path(tmp), spec=SPEC + "{{TODO}}", plan=None, tasks=None)
            rep = cli.check_feature(f)
            joined = "\n".join(rep.errors)
            self.assertIn("placeholders", joined)
            self.assertIn("plan.md is missing", joined)

    def test_acceptance_without_requirement_and_missing_ac_warning(self):
        spec = "- **FR-001**: A\n- **FR-002**: B\n- **AC-001** (FR-404): bad\n"
        tasks = "- [ ] T001 [FR-001, FR-002] all\n"
        with tempfile.TemporaryDirectory() as tmp:
            rep = cli.check_feature(make_feature(Path(tmp), spec=spec, plan="", tasks=tasks))
            self.assertIn("AC-001 references unknown requirement FR-404", rep.errors)
            self.assertIn("FR-001 has no acceptance criterion", rep.warnings)

    def test_plan_unknown_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            rep = cli.check_feature(make_feature(Path(tmp), plan="Uses FR-123"), stage="plan")
            self.assertIn("plan.md references unknown requirement FR-123", rep.errors)


class CommandTests(unittest.TestCase):
    def test_new_numbers_folders_and_fills_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "specs"
            with redirect_stdout(io.StringIO()):
                cli.main(["new", "Dark mode", "--root", str(root)])
                cli.main(["new", "Export CSV", "--root", str(root)])
            names = sorted(p.name for p in root.iterdir())
            self.assertEqual(names, ["001-dark-mode", "002-export-csv"])
            spec = (root / "001-dark-mode" / "spec.md").read_text()
            self.assertIn("# Feature Spec: Dark mode", spec)
            # A fresh scaffold must not pass the check until placeholders are filled.
            self.assertFalse(cli.check_feature(root / "001-dark-mode").ok)

    def test_shipped_templates_have_expected_markers(self):
        for name in ("spec.md", "plan.md", "tasks.md", "constitution.md", "bugfix.md"):
            text = (ROOT / "templates" / name).read_text()
            self.assertIn("{{TODO}}", text, name)

    def test_worked_examples_pass(self):
        for name in ("001-link-shortener", "002-fix-history-dates"):
            rep = cli.check_feature(ROOT / "examples" / "specs" / name)
            self.assertTrue(rep.ok, (name, rep.errors))
            self.assertEqual(rep.warnings, [], name)

    def test_status_and_next_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            f = make_feature(Path(tmp))
            buf = io.StringIO()
            with redirect_stdout(buf):
                self.assertEqual(cli.main(["status", str(f)]), 0)
                self.assertEqual(cli.main(["next", str(f)]), 0)
                self.assertEqual(cli.main(["check", str(f)]), 0)
            out = buf.getvalue()
            self.assertIn("1/3 tasks done (33%)", out)
            self.assertIn("T002 (parallel)", out)
            self.assertIn("OK", out)


if __name__ == "__main__":
    unittest.main()
