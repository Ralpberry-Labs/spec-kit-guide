---
description: Write the technical plan for an approved spec
argument-hint: <feature folder>
---

Arguments: $ARGUMENTS


Read `specs/constitution.md`, `specs/<feature>/spec.md` (approved), and the existing code in the areas this feature touches.

Create `specs/<feature>/plan.md` from `templates/plan.md`:

- Use the project's existing stack, patterns and dependencies. Justify any new dependency against the constitution.
- Fill the constitution check table honestly. If the design needs an exception, say so and why.
- For each real decision, record the options you considered and why you chose one. If a decision depends on a library's current behaviour or version, check its documentation rather than relying on memory.
- Design components, data model, interfaces (with example requests/responses or signatures) and error handling.
- Fill the traceability table: every FR and NFR maps to a design element and at least one test.
- Keep it proportional: a small feature gets a short plan.

Do not write implementation code yet. When done, run `python3 sdd/cli.py check specs/<feature> --stage plan` and summarize the plan in five bullets for my review.
