---
description: Implement the next unblocked task from tasks.md
argument-hint: <feature folder> [task id]
---

Arguments: $ARGUMENTS


Read `specs/constitution.md`, then `specs/<feature>/spec.md`, `plan.md` and `tasks.md`.

Run `python3 sdd/cli.py next specs/<feature>` and pick the first unblocked task (or the one I name: <task id>).

For that task only:
1. Re-read the requirements and acceptance criteria it references.
2. If it is a test task, write tests that fail for the right reason, and run them to show the failure.
3. If it is an implementation task, write the smallest code that makes the related tests pass. Follow the plan; do not add features the spec does not ask for.
4. Run the project's test, lint and type-check commands from the constitution.
5. Tick the task's checkbox in tasks.md and add a one-line note under "Notes" if anything was surprising.

If the spec or plan turns out to be wrong or incomplete, STOP. Do not improvise. Explain the problem and propose an edit to spec.md or plan.md for my approval.

Report: the task, files changed, commands run and their results.
