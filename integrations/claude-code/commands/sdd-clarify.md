---
description: Resolve open questions and ambiguities in a feature spec
argument-hint: <feature folder>
---

Arguments: $ARGUMENTS


Read `specs/<feature>/spec.md`.

1. Find every `[NEEDS CLARIFICATION]` marker, plus any requirement that is ambiguous, untestable, or contradicts another requirement or a non-goal.
2. Ask me up to 5 questions, one at a time, most important first. For each question give 2 to 4 concrete options and your recommendation.
3. After each answer, update spec.md immediately: replace the marker with the decision, adjust requirements and acceptance criteria, and add a line under "Open questions" recording the decision.
4. Stop when no markers remain or I say "enough". Then run `python3 sdd/cli.py check specs/<feature> --stage spec` and report the result.
