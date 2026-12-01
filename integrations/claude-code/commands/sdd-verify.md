---
description: Verify the implementation against the spec's acceptance criteria
argument-hint: <feature folder>
---

Arguments: $ARGUMENTS


Read `specs/<feature>/spec.md`, `plan.md`, `tasks.md` and the implementation.

For every acceptance criterion (AC-xxx), find the test that verifies it and run it. Build a table:

| AC | Requirement(s) | Test (file::name) | Result |

Then check:
- every FR and NFR is covered by a passing test or a recorded manual check
- the implementation does nothing the spec lists as a non-goal
- no behaviour exists in the code that the spec does not describe (undocumented features are drift)
- all tasks are ticked, and `python3 sdd/cli.py check specs/<feature>` passes

Report gaps as a list of concrete follow-up tasks in the tasks.md format. Do not fix them in this step.
