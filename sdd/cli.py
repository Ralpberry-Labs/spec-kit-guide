#!/usr/bin/env python3
"""Spec-driven development helper.

Commands:
    new <name> [--root specs]     scaffold specs/NNN-name/ from templates/
    check <feature-dir>           lint spec.md, plan.md and tasks.md for traceability
    status <feature-dir>          progress summary from task checkboxes
    next <feature-dir>            list tasks whose dependencies are all done

Conventions (see README):
    spec.md   requirements as "- **FR-001**: ..." (also NFR-001), acceptance
              criteria as "- **AC-001** (FR-001): Given ... When ... Then ..."
              open questions as "[NEEDS CLARIFICATION: ...]"
    tasks.md  "- [ ] T001 [FR-001, FR-002] Do something (depends: T000)"
              "[P]" after the ID marks a task that can run in parallel
Standard library only.
"""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

REQ_DEF = re.compile(r"^\s*[-*]\s+\*\*((?:N?FR)-\d{3})\*\*\s*:?\s*(.*)$")
AC_DEF = re.compile(r"^\s*[-*]\s+\*\*(AC-\d{3})\*\*\s*\(([^)]*)\)\s*:?\s*(.*)$")
REQ_REF = re.compile(r"\bN?FR-\d{3}\b")
CLARIFY = re.compile(r"\[NEEDS CLARIFICATION:[^\]]*\]")
TASK = re.compile(r"^\s*[-*]\s+\[([ xX])\]\s+(T\d{3})\b(.*)$")
DEPENDS = re.compile(r"\(depends(?: on)?:\s*([^)]*)\)", re.I)
TASK_ID = re.compile(r"\bT\d{3}\b")
PLACEHOLDER = re.compile(r"\{\{[A-Z_]+\}\}")


@dataclass
class Task:
    id: str
    done: bool
    text: str
    reqs: list[str]
    depends: list[str]
    parallel: bool
    line: int


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def parse_requirements(text: str) -> dict[str, str]:
    reqs: dict[str, str] = {}
    for line in text.splitlines():
        m = REQ_DEF.match(line)
        if m:
            reqs.setdefault(m.group(1), m.group(2).strip())
    return reqs


def parse_acceptance(text: str) -> dict[str, list[str]]:
    acs: dict[str, list[str]] = {}
    for line in text.splitlines():
        m = AC_DEF.match(line)
        if m:
            acs[m.group(1)] = REQ_REF.findall(m.group(2))
    return acs


def parse_tasks(text: str) -> list[Task]:
    tasks = []
    for n, line in enumerate(text.splitlines(), start=1):
        m = TASK.match(line)
        if not m:
            continue
        rest = m.group(3)
        dep_match = DEPENDS.search(rest)
        depends = TASK_ID.findall(dep_match.group(1)) if dep_match else []
        tasks.append(Task(
            id=m.group(2), done=m.group(1) in "xX", text=rest.strip(),
            reqs=REQ_REF.findall(rest), depends=depends,
            parallel=bool(re.match(r"\s*\[P\]", rest)), line=n,
        ))
    return tasks


def find_cycle(tasks: list[Task]) -> list[str] | None:
    graph = {t.id: t.depends for t in tasks}
    state: dict[str, int] = {}
    stack: list[str] = []

    def visit(node: str) -> list[str] | None:
        state[node] = 1
        stack.append(node)
        for dep in graph.get(node, []):
            if dep not in graph:
                continue
            if state.get(dep) == 1:
                return stack[stack.index(dep):] + [dep]
            if state.get(dep, 0) == 0:
                found = visit(dep)
                if found:
                    return found
        stack.pop()
        state[node] = 2
        return None

    for t in tasks:
        if state.get(t.id, 0) == 0:
            cycle = visit(t.id)
            if cycle:
                return cycle
    return None


def _read(path: Path) -> str | None:
    return path.read_text(encoding="utf-8") if path.is_file() else None


def check_feature(feature: Path, *, stage: str = "tasks") -> Report:
    """Lint a feature folder. stage: 'spec', 'plan' or 'tasks' (how far along it is)."""
    rep = Report()
    spec = _read(feature / "spec.md")
    if spec is None:
        rep.errors.append("spec.md is missing")
        return rep

    for name in ("spec.md", "plan.md", "tasks.md"):
        body = _read(feature / name)
        if body and PLACEHOLDER.search(body):
            rep.errors.append(f"{name} still contains template placeholders like {PLACEHOLDER.search(body).group(0)}")

    reqs = parse_requirements(spec)
    if not reqs:
        rep.errors.append("spec.md defines no requirements (expected lines like '- **FR-001**: ...')")
    for rid, text in reqs.items():
        if not text:
            rep.errors.append(f"{rid} has no description")
    acs = parse_acceptance(spec)
    covered_by_ac = {r for refs in acs.values() for r in refs}
    for ac, refs in acs.items():
        for r in refs:
            if r not in reqs:
                rep.errors.append(f"{ac} references unknown requirement {r}")
        if not refs:
            rep.errors.append(f"{ac} does not reference a requirement")
    for rid in reqs:
        if rid.startswith("FR") and rid not in covered_by_ac:
            rep.warnings.append(f"{rid} has no acceptance criterion")

    open_questions = CLARIFY.findall(spec)
    if open_questions:
        msg = f"spec.md has {len(open_questions)} unresolved [NEEDS CLARIFICATION] marker(s)"
        (rep.warnings if stage == "spec" else rep.errors).append(msg)

    if stage == "spec":
        return rep

    plan = _read(feature / "plan.md")
    if plan is None:
        rep.errors.append("plan.md is missing")
    else:
        for r in sorted(set(REQ_REF.findall(plan)) - set(reqs)):
            rep.errors.append(f"plan.md references unknown requirement {r}")

    if stage == "plan":
        return rep

    tasks_text = _read(feature / "tasks.md")
    if tasks_text is None:
        rep.errors.append("tasks.md is missing")
        return rep
    tasks = parse_tasks(tasks_text)
    if not tasks:
        rep.errors.append("tasks.md has no tasks (expected '- [ ] T001 ...')")
        return rep
    seen: set[str] = set()
    for t in tasks:
        if t.id in seen:
            rep.errors.append(f"duplicate task id {t.id} (line {t.line})")
        seen.add(t.id)
    for t in tasks:
        for r in t.reqs:
            if r not in reqs:
                rep.errors.append(f"{t.id} references unknown requirement {r}")
        for d in t.depends:
            if d not in seen:
                rep.errors.append(f"{t.id} depends on unknown task {d}")
            if d == t.id:
                rep.errors.append(f"{t.id} depends on itself")
    cycle = find_cycle(tasks)
    if cycle:
        rep.errors.append("dependency cycle: " + " -> ".join(cycle))
    covered = {r for t in tasks for r in t.reqs}
    for rid in reqs:
        if rid not in covered:
            rep.errors.append(f"{rid} is not covered by any task")
    return rep


def ready_tasks(tasks: list[Task]) -> list[Task]:
    done = {t.id for t in tasks if t.done}
    return [t for t in tasks if not t.done and all(d in done for d in t.depends)]


def next_number(root: Path) -> int:
    nums = [int(m.group(1)) for p in root.glob("*") if p.is_dir() and (m := re.match(r"(\d{3})-", p.name))]
    return max(nums, default=0) + 1


def slugify(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if not slug:
        raise ValueError("feature name must contain letters or digits")
    return slug[:50].rstrip("-")


def cmd_new(args) -> int:
    root = Path(args.root)
    root.mkdir(parents=True, exist_ok=True)
    folder = root / f"{next_number(root):03d}-{slugify(args.name)}"
    folder.mkdir()
    templates = Path(args.templates)
    for name in ("spec.md", "plan.md", "tasks.md"):
        src = templates / name
        text = src.read_text(encoding="utf-8") if src.is_file() else f"# {name}\n"
        (folder / name).write_text(text.replace("{{FEATURE_NAME}}", args.name), encoding="utf-8")
    print(folder)
    return 0


def _print_report(rep: Report) -> int:
    for w in rep.warnings:
        print(f"WARN  {w}")
    for e in rep.errors:
        print(f"ERROR {e}")
    print("OK" if rep.ok else f"FAILED with {len(rep.errors)} error(s)")
    return 0 if rep.ok else 1


def main(argv: list[str] | None = None) -> int:
    default_templates = Path(__file__).resolve().parent.parent / "templates"
    p = argparse.ArgumentParser(prog="sdd", description="Spec-driven development helper")
    sub = p.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("new", help="scaffold a new feature folder")
    n.add_argument("name")
    n.add_argument("--root", default="specs")
    n.add_argument("--templates", default=str(default_templates))
    c = sub.add_parser("check", help="lint a feature folder")
    c.add_argument("feature")
    c.add_argument("--stage", choices=["spec", "plan", "tasks"], default="tasks")
    s = sub.add_parser("status", help="show task progress")
    s.add_argument("feature")
    x = sub.add_parser("next", help="list unblocked tasks")
    x.add_argument("feature")
    args = p.parse_args(argv)

    if args.cmd == "new":
        return cmd_new(args)
    feature = Path(args.feature)
    if args.cmd == "check":
        return _print_report(check_feature(feature, stage=args.stage))
    tasks = parse_tasks(_read(feature / "tasks.md") or "")
    if args.cmd == "status":
        done = sum(t.done for t in tasks)
        pct = (100 * done // len(tasks)) if tasks else 0
        print(f"{done}/{len(tasks)} tasks done ({pct}%)")
        for t in tasks:
            print(f"  [{'x' if t.done else ' '}] {t.id} {t.text}")
        return 0
    if args.cmd == "next":
        ready = ready_tasks(tasks)
        if not ready:
            print("No unblocked tasks." if any(not t.done for t in tasks) else "All tasks done.")
        for t in ready:
            print(f"{t.id}{' (parallel)' if t.parallel else ''}: {t.text}")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
