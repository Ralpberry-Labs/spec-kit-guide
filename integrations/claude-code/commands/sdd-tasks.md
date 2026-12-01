---
description: Break a plan into small, traceable tasks
argument-hint: <feature folder>
---

Arguments: $ARGUMENTS


Read `specs/<feature>/spec.md` and `specs/<feature>/plan.md`.

Create `specs/<feature>/tasks.md` from `templates/tasks.md`:

- Format each task exactly as: `- [ ] T001 [P] [FR-001, FR-002] Imperative description (depends: T000)`.
- Each task is small enough to finish and verify in one sitting, and leaves the code working.
- Order: setup, tests first (they should fail), implementation that makes them pass, integration, verification.
- Mark `[P]` only for tasks that touch different files and share no state.
- Every FR and NFR must be covered by at least one task. Reference acceptance criteria IDs in task descriptions where relevant.
- Declare dependencies explicitly; there must be no cycles.

Then run `python3 sdd/cli.py check specs/<feature>` and fix every error it reports.
