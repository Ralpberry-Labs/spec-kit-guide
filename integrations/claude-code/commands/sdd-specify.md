---
description: Write a feature spec (what and why) from a short description
argument-hint: <feature description>
---

Arguments: $ARGUMENTS


Read `specs/constitution.md` and `templates/spec.md`.

Create `specs/<NNN-feature-name>/spec.md` for this feature:

<describe the feature in a few sentences: who it is for, the problem, what success looks like>

Rules:
- Describe WHAT and WHY only. No frameworks, endpoints, schemas or class names.
- One behaviour per functional requirement, with stable IDs (FR-001, FR-002, ...).
- Make every requirement testable. Add Given/When/Then acceptance criteria that reference requirement IDs.
- List non-goals and edge cases.
- Do not guess. Wherever the description is ambiguous or missing a decision, write `[NEEDS CLARIFICATION: <specific question>]` inline. Prefer three precise questions over ten vague ones.
- Remove every `{{TODO}}` placeholder.

When done, list the clarification questions for me, numbered, each with your suggested default answer.
