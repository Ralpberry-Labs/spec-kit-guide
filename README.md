# Spec Kit Guide: Spec-Driven Development with AI Coding Agents (Templates, Prompts and a Checker)

**Spec-driven development (SDD)** is a way of building software with AI coding agents where you write down *what* to build and *why* before any code exists, then let the agent plan, break down and implement the work against that written spec. This repository is a practical, tool-agnostic guide to the full loop (**constitution, spec, clarify, plan, tasks, implement, verify**) with copy-paste templates, ready-made prompts, Claude Code slash commands, and a small Python checker that verifies every requirement is planned, tasked and tested.

It is an independent, tool-agnostic spec kit: plain Markdown files and a small script, no installer or vendor lock-in. It is for developers and teams using Claude Code, Cursor, GitHub Copilot, Codex, Gemini CLI or any other coding agent who are tired of "vibe coding" results that drift from what they actually wanted.

> Last reviewed: December 2026. Tool names and commands mentioned below were checked at that date.

## Contents

- [Why spec-driven development?](#why-spec-driven-development)
- [The workflow at a glance](#the-workflow-at-a-glance)
- [Quick start](#quick-start)
- [Step 0: the constitution](#step-0-the-constitution)
- [Step 1: specify](#step-1-specify)
- [Step 2: clarify](#step-2-clarify)
- [Step 3: plan](#step-3-plan)
- [Step 4: tasks](#step-4-tasks)
- [Step 5: implement](#step-5-implement)
- [Step 6: verify](#step-6-verify)
- [Changing the spec after you start](#changing-the-spec-after-you-start)
- [Working in an existing codebase](#working-in-an-existing-codebase)
- [Bug fixes with a mini-spec](#bug-fixes-with-a-mini-spec)
- [The sdd checker](#the-sdd-checker)
- [Using it with your agent](#using-it-with-your-agent)
- [How big should a spec be?](#how-big-should-a-spec-be)
- [Anti-patterns](#anti-patterns)
- [Worked example: a link shortener](#worked-example-a-link-shortener)
- [Worked example: a bug fix](#worked-example-a-bug-fix)
- [Spec quality rubric](#spec-quality-rubric)
- [Spec-driven tools compared](#spec-driven-tools-compared)
- [Related tools and further reading](#related-tools-and-further-reading)
- [FAQ](#faq)
- [Where to go next](#where-to-go-next)
- [Repository layout](#repository-layout)
- [Contributing](#contributing)
- [License](#license)
- [More free resources](#more-free-resources)

## Why spec-driven development?

Coding agents are fast and literal. Given a one-line prompt, they fill every gap with a guess, and you only discover the guesses when you read the code. Common symptoms:

- The feature "works" but handles edge cases differently than you would have.
- The agent adds things you did not ask for (and misses things you assumed were obvious).
- A long session drifts: by hour two, nobody remembers what "done" meant.
- Reviewing a 1,500-line diff with no written intent is slow and unreliable.

Writing a spec first moves the important decisions to the cheapest point: **before code exists**. A spec is also the best context you can give an agent. It is short, stable, unambiguous, and it doubles as the acceptance test list.

SDD is not a return to heavyweight waterfall documents. Specs here are short (one or two pages for a typical feature), live next to the code in the repository, and change through review like code does.

## The workflow at a glance

```text
 constitution.md        project-wide rules (once per project)
        │
        ▼
 1. specify   ──►  spec.md     WHAT and WHY, testable requirements (FR-001...)
 2. clarify   ──►  spec.md     every [NEEDS CLARIFICATION] resolved by a human
 3. plan      ──►  plan.md     HOW: design, decisions, traceability
 4. tasks     ──►  tasks.md    small ordered tasks, each linked to requirements
 5. implement ──►  code        one task at a time, tests first
 6. verify    ──►  report      every acceptance criterion has a passing test
```

Two rules hold the whole thing together:

1. **Humans approve the transitions.** You review and approve the spec before planning, and the plan before tasks. These are short documents, so the reviews are quick.
2. **Everything traces.** Requirements have IDs. Acceptance criteria, plan sections and tasks reference those IDs. The [checker](#the-sdd-checker) fails if a requirement is not covered.

## Quick start

```bash
git clone https://github.com/Ralpberry-Labs/spec-kit-guide.git
cd your-project

# Copy the templates, prompts and checker into your repository
cp -r ../spec-kit-guide/{templates,prompts,sdd} .
mkdir -p specs && cp templates/constitution.md specs/constitution.md

# Optional: Claude Code slash commands (/sdd-specify, /sdd-plan, ...)
mkdir -p .claude/commands && cp ../spec-kit-guide/integrations/claude-code/commands/*.md .claude/commands/

# Scaffold a feature
python3 sdd/cli.py new "Export invoices as CSV"
# -> specs/001-export-invoices-as-csv/{spec,plan,tasks}.md

# After writing the spec (yourself or with the agent)
python3 sdd/cli.py check specs/001-export-invoices-as-csv --stage spec
```

Requirements: Python 3.10+ for the checker (standard library only). The templates and prompts work with any agent.

## Step 0: the constitution

The constitution ([`templates/constitution.md`](templates/constitution.md)) is a one-page file of rules that apply to every feature: product principles, engineering principles, technical constraints, quality bars, and rules for agents. Agents read it at every step.

Good constitution rules are **specific and checkable**:

| Weak | Strong |
| --- | --- |
| Write clean code | Functions over 50 lines need a comment explaining why they cannot be split |
| Be secure | All user input is validated at the HTTP boundary with the shared schema library |
| Keep it fast | Pages load in under 2 s on a mid-range phone over 4G (Lighthouse mobile preset) |
| Test things | `make test` and `make lint` pass before a task is ticked |
| Use modern tools | Python 3.12, FastAPI, PostgreSQL 16; no new runtime dependency without a plan entry |

Include an **agent rules** section. The most valuable rule: *"Never change the spec silently. If implementation reveals a problem, stop and propose a spec change."* It turns agent improvisation into a reviewable question.

If you already have a `CLAUDE.md`, `AGENTS.md` or contributor guide, link to the constitution from it rather than duplicating rules.

## Step 1: specify

The spec ([`templates/spec.md`](templates/spec.md)) describes **what** the feature does and **why**, from the user's point of view. It never mentions frameworks, tables, endpoints or class names. Keeping the "how" out makes the spec reviewable by anyone on the team and stops the agent from locking in a design before it has thought about one.

Sections: problem, goals, **non-goals**, users and scenarios, edge cases, functional requirements, non-functional requirements, acceptance criteria, key entities, open questions.

### Writing requirements an agent cannot misread

One behaviour per requirement, with a stable ID that never changes:

```markdown
- **FR-001**: The system shall create a short link for any valid http or https URL submitted by a signed-in team member.
- **FR-002**: When no alias is given, the system shall generate a random 7-character alias using letters and digits.
```

The **EARS** patterns (Easy Approach to Requirements Syntax) give requirements a consistent shape that is hard to misread:

| Pattern | Template | Example |
| --- | --- | --- |
| Ubiquitous | The system shall *response*. | The system shall store prices as integer cents. |
| Event-driven | When *trigger*, the system shall *response*. | When a payment fails, the system shall email the account owner within 5 minutes. |
| State-driven | While *state*, the system shall *response*. | While the account is suspended, the system shall reject new orders. |
| Unwanted behaviour | If *condition*, then the system shall *response*. | If the upload exceeds 20 MB, then the system shall reject it with a size error. |
| Optional feature | Where *feature is included*, the system shall *response*. | Where SSO is enabled, the system shall hide the password form. |

Testability checklist for each requirement:

- Could two people disagree about whether it is met? Then it is ambiguous. Add a number, a list, or an example.
- Does it contain "fast", "easy", "user-friendly", "robust", "etc."? Replace with something measurable.
- Does it describe a mechanism ("use Redis")? Move it to the plan.

### Acceptance criteria

Each criterion is a Given/When/Then example that references the requirement(s) it verifies. These become tests almost one-to-one:

```markdown
- **AC-004** (FR-003): Given the alias "team-offsite" is free, when a member requests it,
  then the link uses it; when a second member requests it, then they see "alias already in use".
```

Write at least one criterion per functional requirement, and add criteria for the edge cases (empty input, duplicates, permissions, limits).

### Non-goals are not optional

Agents are eager. Without explicit non-goals, they will helpfully add editing, analytics, admin screens and settings pages. A short non-goals list ("no editing of existing links", "no QR codes") is the cheapest scope control you have.

### Mark what you do not know

The agent writing the spec should not guess. Every ambiguity becomes an inline marker:

```markdown
- **FR-007**: The owner shall be able to set an expiry date. [NEEDS CLARIFICATION: is there a maximum lifetime?]
```

Prompt: [`prompts/01-specify.md`](prompts/01-specify.md).

## Step 2: clarify

Before planning, every marker gets resolved by a human. A good clarification loop:

1. The agent lists open questions, **most important first**, each with two to four concrete options and a recommendation.
2. You answer one at a time.
3. The agent updates the spec immediately after each answer and records the decision.
4. Stop when no markers remain.

Ask the agent to also look for problems you did not mark: contradictions between requirements, requirements that conflict with non-goals, missing error behaviour, and untestable wording.

Then run:

```bash
python3 sdd/cli.py check specs/001-feature --stage spec
```

At the `spec` stage, remaining markers are warnings. At later stages they are errors, so you cannot accidentally plan around an open question.

Prompt: [`prompts/02-clarify.md`](prompts/02-clarify.md).

## Step 3: plan

The plan ([`templates/plan.md`](templates/plan.md)) is where the **how** lives: technical context, a constitution check, research and decisions, design (components, data model, interfaces, error handling), a traceability table, risks and rollout.

What makes a plan good:

- **It reuses the codebase.** Ask the agent to read the code in the affected areas first and to name existing modules it will extend. A plan that reinvents an existing helper is a red flag.
- **Decisions show their alternatives.** "302 instead of 301 because browsers cache 301 and that would hide clicks" is a decision a reviewer can evaluate. "Use 302" is not.
- **Current facts are checked.** If a decision depends on a library version, an API limit or a pricing tier, the agent should look it up rather than rely on training data.
- **The constitution check is honest.** Exceptions are allowed, but they are written down with a reason.
- **Traceability is complete.** Every FR and NFR maps to a design element and a test.

```markdown
| Requirement | Design element | Test(s) |
| --- | --- | --- |
| FR-003 | aliases.validate(), unique key on links.alias | AC-004, AC-005 |
| NFR-003 | no visitor columns in schema | schema review |
```

Review the plan the same way you review an architecture proposal: is it the simplest design that satisfies the spec? Then approve it.

Prompt: [`prompts/03-plan.md`](prompts/03-plan.md).

## Step 4: tasks

[`templates/tasks.md`](templates/tasks.md) turns the plan into an ordered checklist. Each line follows one format, which both humans and the checker can read:

```markdown
- [ ] T005 [FR-002, FR-003] Implement aliases.generate() and aliases.validate() until T003 passes (depends: T003)
- [ ] T004 [P] [FR-001, FR-004] Write integration tests for create and redirect flows (depends: T001)
```

- `T005`: stable task ID
- `[P]`: optional, can run in parallel with other `[P]` tasks (different files, no shared state)
- `[FR-002, FR-003]`: the requirements this task serves
- `(depends: T003)`: tasks that must be done first

Guidelines:

- **Small.** A task should be finishable and verifiable in one sitting. If you cannot describe how to verify it, split it.
- **Tests first.** Write failing tests for the acceptance criteria before the code that satisfies them, or in the same task.
- **Always releasable.** Each task leaves the main branch working.
- **Complete coverage.** Every requirement appears in at least one task. The checker enforces this.

Prompt: [`prompts/04-tasks.md`](prompts/04-tasks.md).

## Step 5: implement

Implementation is a loop over tasks, **one at a time**:

1. `python3 sdd/cli.py next specs/001-feature` lists the tasks whose dependencies are done.
2. The agent re-reads the requirements and acceptance criteria the task references.
3. Test tasks: write tests and show them failing for the right reason.
4. Implementation tasks: write the smallest code that makes those tests pass, following the plan.
5. Run the quality gates from the constitution (tests, lint, types).
6. Tick the checkbox and add a note if anything was surprising.

Two rules make this loop safe:

- **No improvising.** If the agent discovers that the spec or plan is wrong, it stops and proposes an edit. You approve the edit, then work continues. This keeps the documents true.
- **Fresh context per task is fine.** Because state lives in files (spec, plan, tasks with checkboxes and notes), a new session or a different agent can pick up exactly where the last one stopped. This is one of the biggest practical benefits of SDD for long features.

Parallel `[P]` tasks can be handed to separate agents or subagents, ideally in separate git worktrees, then merged.

Prompt: [`prompts/05-implement.md`](prompts/05-implement.md).

## Step 6: verify

When all tasks are ticked, verify against the spec, not against the task list:

- Build a table of every acceptance criterion, the test that checks it, and the result.
- Check that nothing the spec lists as a non-goal was built.
- Look for **drift**: behaviour in the code that the spec does not describe. Either it is a missing requirement (update the spec) or it is scope creep (remove it).
- Run `python3 sdd/cli.py check specs/001-feature`.

Gaps become new tasks in the same format. Then you are done, and the spec, plan and tasks stay in the repository as documentation of what was built and why.

Prompt: [`prompts/06-verify.md`](prompts/06-verify.md).

## Changing the spec after you start

Specs change. That is fine, as long as changes are explicit:

1. Edit `spec.md` first. Add new requirements with **new IDs**; never reuse or renumber old ones. Mark removed requirements as `Removed in <date>: reason` instead of deleting the line, if anything already references them.
2. Update `plan.md` where the design is affected.
3. Add or adjust tasks; the checker will tell you which requirements lost coverage.
4. Review the change like a code change. Small spec diffs are easy to review; that is the point.

If you find yourself changing the spec on every task, the feature was probably under-clarified. Spend more time in step 2 next time.

## Working in an existing codebase

Most real work is "brownfield": adding to code that already exists. Adjustments:

- **Specify the change, not the system.** The spec covers the new or changed behaviour. Add a short "Current behaviour" paragraph to the problem section so the agent knows what exists.
- **Plan from the code.** The plan step must start by reading the affected modules, their tests and conventions. Ask the agent to list the files it expects to touch; review that list.
- **Characterization tests first.** Before changing risky legacy code, add tests that capture today's behaviour, so you notice unintended changes.
- **Keep specs per feature.** Do not try to write a spec for the whole legacy system. Specs accumulate naturally, one feature at a time.

## Bug fixes with a mini-spec

Bugs deserve a spec too, just a tiny one. [`templates/bugfix.md`](templates/bugfix.md) captures observed versus expected behaviour, a reproduction, the requirement for the fix, an acceptance criterion, the root cause, and three standard tasks:

```markdown
- [ ] T001 [NFR-001] Write a failing regression test for the reproduction
- [ ] T002 [FR-001] Fix the root cause (depends: T001)
- [ ] T003 [FR-001] Check other call sites for the same bug (depends: T002)
```

The "failing test first" rule is the most valuable part: it proves the test actually detects the bug.

The bugfix template keeps everything in one file for convenience. To use the checker on it, split it into `spec.md` and `tasks.md` in a feature folder.

## The sdd checker

[`sdd/cli.py`](sdd/cli.py) is a single-file, standard-library Python tool. It understands the conventions used in the templates.

| Command | What it does |
| --- | --- |
| `python3 sdd/cli.py new "<name>" [--root specs]` | Creates `specs/NNN-name/` with spec, plan and tasks from `templates/`, numbered after the highest existing folder |
| `python3 sdd/cli.py check <folder> [--stage spec\|plan\|tasks]` | Lints the feature folder (see below); exit code 1 on errors |
| `python3 sdd/cli.py status <folder>` | Progress from checkboxes, e.g. `3/10 tasks done (30%)` |
| `python3 sdd/cli.py next <folder>` | Tasks whose dependencies are all done, with `[P]` tasks flagged as parallel |

What `check` verifies:

- spec has at least one requirement; every requirement has a description
- every acceptance criterion references existing requirements; functional requirements without a criterion are warned about
- no `[NEEDS CLARIFICATION]` markers remain (warning at `--stage spec`, error later)
- no unfilled `{{TODO}}` or other `{{PLACEHOLDER}}` markers remain in any file
- the plan references only requirements that exist
- task IDs are unique; tasks reference existing requirements and existing tasks
- the dependency graph has no cycles
- **every requirement is covered by at least one task**

Run it in CI or a pre-commit hook so traceability never silently breaks:

```bash
for f in specs/[0-9][0-9][0-9]-*/; do python3 sdd/cli.py check "$f" || exit 1; done
```

Run the checker's own tests:

```bash
python3 -m unittest discover -s tests -v
```

## Using it with your agent

The prompts in [`prompts/`](prompts/) are plain Markdown and work with any agent: paste them, replacing the angle-bracket parts.

### Claude Code

Copy [`integrations/claude-code/commands/`](integrations/claude-code/commands/) into your project's `.claude/commands/`. You get six slash commands:

```text
/sdd-specify  Let users export invoices as CSV from the billing page
/sdd-clarify  specs/004-export-invoices-csv
/sdd-plan     specs/004-export-invoices-csv
/sdd-tasks    specs/004-export-invoices-csv
/sdd-implement specs/004-export-invoices-csv T003
/sdd-verify   specs/004-export-invoices-csv
```

Each command file has `description` and `argument-hint` frontmatter, and `$ARGUMENTS` is replaced with what you type after the command. Claude Code has merged custom commands into its skills system; files in `.claude/commands/` keep working, and you can turn each one into a skill (`.claude/skills/sdd-plan/SKILL.md`) if you want to bundle extra files with it. Put a line in `CLAUDE.md` such as "Follow the workflow in specs/constitution.md for any feature larger than a bug fix" so the agent uses it unprompted.

### Other agents

- Put a short pointer in the instruction file your tool reads (`AGENTS.md`, `.github/copilot-instructions.md`, `GEMINI.md`, Cursor rules): where the constitution is, and that features follow spec, plan, tasks.
- Save the prompts as reusable prompts or custom commands in whatever format your tool supports.
- Keep the files in the repository, not in the tool. The workflow then survives switching tools.

## How big should a spec be?

| Change | Recommended process |
| --- | --- |
| Typo, copy change, dependency bump | No spec. Just do it. |
| Bug fix | Mini-spec (bugfix template) |
| Small feature (hours) | Short spec, plan can be a few bullets, 3 to 8 tasks |
| Typical feature (days) | Full spec, plan and tasks |
| Large feature or new system | Split into several specs, each independently shippable |

Signs your spec is too big: more than about 15 functional requirements, several unrelated user types, or tasks that span weeks. Split it along user-visible slices.

## Anti-patterns

- **Implementation in the spec.** "Store links in Redis with a TTL" in `spec.md`. Move it to the plan, and replace it with the behaviour you need ("links expire at their expiry date").
- **Rubber-stamp review.** Approving a 6-page agent-generated spec without reading it. If it is too long to read, it is too long.
- **Spec theatre.** Writing specs after the code to tick a box. The value comes from deciding before building.
- **Silent drift.** Agent changes behaviour during implementation and nobody updates the spec. The "stop and propose" rule prevents it.
- **Giant tasks.** "Implement the backend." Unverifiable, unreviewable. Split until each task has a clear test.
- **Unresolved questions planned around.** The plan makes assumptions about open questions, and nobody notices. The checker blocks this.
- **One spec forever.** Specs are per feature. A growing "master spec" becomes stale within weeks.

## Worked example: a link shortener

[`examples/specs/001-link-shortener/`](examples/specs/001-link-shortener/) is a complete, checker-clean example:

- [`spec.md`](examples/specs/001-link-shortener/spec.md): 7 functional and 3 non-functional requirements, 9 acceptance criteria, explicit non-goals (no editing, no analytics, no QR codes), edge cases.
- [`plan.md`](examples/specs/001-link-shortener/plan.md): one table, documented decisions (302 vs 301 redirects; counter column vs click rows), full traceability table.
- [`tasks.md`](examples/specs/001-link-shortener/tasks.md): 10 tasks in four phases, three already done, with parallel markers and dependencies.

Try the tools on it:

```bash
python3 sdd/cli.py check  examples/specs/001-link-shortener   # OK
python3 sdd/cli.py status examples/specs/001-link-shortener   # 3/10 tasks done (30%)
python3 sdd/cli.py next   examples/specs/001-link-shortener   # T004 (parallel), T005
```

Notice how the plan's redirect decision traces back to two requirements (click counting and expiry). That is the kind of reasoning that gets lost without written specs, and the kind an agent will happily get wrong without them.

## Worked example: a bug fix

[`examples/specs/002-fix-history-dates/`](examples/specs/002-fix-history-dates/) shows the lightweight path for a bug: a time zone display error where users west of UTC see dates one day early.

- The **spec** pins the reproduction with exact values (an edit at 02:30 UTC shown in Los Angeles and Tokyo), so the acceptance criteria are directly testable.
- The **non-goals** stop a "while we are here" redesign of timestamp storage.
- The **tasks** start with a failing regression test, and the notes record that it failed for the right reason before the fix.
- T004 asks the agent to look for the same bug elsewhere, which is where many bug fixes quietly stop short.

## Spec quality rubric

Use this when reviewing a spec, whether a human or an agent wrote it. Score each row 0 (missing), 1 (partial) or 2 (good); anything below 12 of 16 needs another pass.

| Criterion | 2 points looks like |
| --- | --- |
| Problem | One paragraph: who, what is wrong, evidence |
| Scope | Goals and explicit non-goals |
| Requirements | One behaviour each, stable IDs, testable wording |
| Acceptance criteria | Given/When/Then with concrete values, covering every FR |
| Edge cases | Empty, large, concurrent, permission and failure cases listed |
| No implementation | No frameworks, tables, endpoints or class names |
| Open questions | None left, or each one marked and owned |
| Size | Fits on one or two pages; otherwise split |

**Requirement smells** to fix during review:

| Smell | Example | Better |
| --- | --- | --- |
| Vague adjective | "Search should be fast" | "Search returns results within 300 ms at p95 for 10,000 notes" |
| Compound requirement | "Users can export and share notes" | Two requirements with two IDs |
| Hidden design | "Store sessions in Redis" | "Sessions survive a server restart" |
| Escape clause | "Where possible, the system should..." | Decide: it either shall, or it is a non-goal |
| Undefined term | "Active users can..." | Define "active" in key entities |
| Untestable negative | "The system shall never be slow" | A measurable limit |

## Spec-driven tools compared

Spec-driven development is a practice, not a product; several tools package it. Descriptions are ours, based on each project's documentation at review time.

| Approach | What you get | Artifacts | Good fit when |
| --- | --- | --- | --- |
| This repo | Templates, prompts, Claude Code commands and a traceability checker; plain files, any agent | `specs/NNN-*/spec.md`, `plan.md`, `tasks.md` | You want a lightweight, tool-agnostic workflow you can read and change |
| [Kiro](https://kiro.dev/docs/specs/) | An AI IDE with built-in specs | `requirements.md` (with EARS-style criteria), `design.md`, `tasks.md` | You want specs integrated in the editor |
| [OpenSpec](https://github.com/Fission-AI/OpenSpec) | A lightweight npm CLI | A folder per change under `openspec/changes/` with proposal, specs, design and tasks; specs updated when the change is archived | You prefer change proposals against living specs |
| [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD) | An agile method with named agent roles | Planning and design stages before build, with a fast lane for small changes | You want a fuller, role-based process |

**Picks:** start with plain files and the checker (this repo) to learn the habits; move to an integrated tool if your team wants the workflow inside the editor; whatever you choose, keep the documents in the repository where they are reviewed like code.

## Related tools and further reading

Tools with built-in spec-driven workflows (descriptions are ours; check each project for current details):

- [Kiro](https://kiro.dev/docs/specs/): an AI IDE whose "specs" feature produces `requirements.md` (with EARS-style acceptance criteria), `design.md` and `tasks.md`.

Background reading:

- [Gherkin reference](https://cucumber.io/docs/gherkin/reference/) (Cucumber): the Given/When/Then format used for acceptance criteria.
- [Architecture Decision Records](https://adr.github.io/): a lightweight format for recording decisions, complementary to the plan's decision log.
- [Claude Code slash commands](https://code.claude.com/docs/en/slash-commands): how project commands in `.claude/commands/` work.

## FAQ

**Is this slower than just prompting?** For a ten-minute change, yes, so do not use it there. For anything that takes more than an hour, writing a page of spec usually saves far more time in rework and review than it costs.

**Who writes the spec, me or the agent?** Either. A common split: you write a paragraph of intent, the agent drafts the spec with clarification markers, you answer the questions. You own the result.

**Do I need the Python checker?** No. The workflow works with templates and prompts alone. The checker catches the mistakes people (and agents) make most often: uncovered requirements, dangling references and forgotten questions.

**Can I change the ID formats?** Yes, but update the regular expressions at the top of `sdd/cli.py` to match.

**Where should the files live?** In the repository, next to the code, under `specs/`. They are reviewed in pull requests and serve as documentation later.

**What is spec-driven development in simple terms?** Write down what you want and why, get it reviewed, then let the AI plan and build against that document, checking off small tasks that each trace back to a requirement.

**Is spec-driven development the same as waterfall?** No. Specs here are short, per feature, written days (not months) before the code, and change through review when you learn something. The point is to make decisions explicit, not to freeze them.

**How is a spec different from a PRD?** A product requirements document often covers a whole product area for many readers. A feature spec is smaller and written to be executed: numbered, testable requirements and acceptance criteria an agent can implement and verify.

**Does this work for agents running unattended?** It helps most there. A long-running or background agent with a spec, a plan and a task list has a stable definition of done and can resume after interruptions by reading the files.

**How do I keep specs from going stale?** Change the spec first, in the same pull request as the code change, and run the checker in CI. Treat behaviour that is not in the spec as drift to resolve.

## Where to go next

- Try the loop on a real feature: `python3 sdd/cli.py new "<your feature>"`, then the prompts in order.
- Measure what you ship: [LLM Evals for Beginners](https://github.com/Ralpberry-Labs/llm-evals-for-beginners) for evaluating AI features with test sets.
- Give your agent specialists for each step: [Claude Code Agents](https://github.com/Ralpberry-Labs/claude-code-agents) includes `architect`, `test-writer`, `code-reviewer` and `adr-writer` subagents that fit this workflow.
- Background on requirements: the [Gherkin reference](https://cucumber.io/docs/gherkin/reference/) for Given/When/Then, and [Architecture Decision Records](https://adr.github.io/) for recording plan decisions.
- Agent instructions across tools: [AGENTS.md](https://agents.md/).

## Repository layout

```text
spec-kit-guide/
├── templates/                 # constitution, spec, plan, tasks, bugfix
├── prompts/                   # 01-specify ... 06-verify, agent-agnostic
├── integrations/claude-code/commands/   # /sdd-* slash commands
├── sdd/cli.py                 # scaffold, check, status, next (stdlib only)
├── examples/specs/001-link-shortener/   # complete worked example (feature)
├── examples/specs/002-fix-history-dates/ # worked example (bug fix)
├── tests/test_sdd.py
├── LICENSE
└── README.md
```

## Contributing

Pull requests are welcome: better templates, prompts for more agents, more worked examples, and checker improvements. Please keep templates short, keep the checker dependency-free, add tests for new checks (`python3 -m unittest discover -s tests`), and keep every tool reference accurate.

## License

[MIT](LICENSE).

If this workflow helps your team ship with fewer surprises, a star helps others find it.

## More free resources
Part of the [Ralpberry Labs](https://github.com/Ralpberry-Labs) open-source collection. See also [Top 100 Open Source](https://github.com/Ralpberry-Labs/top-100-oss).
