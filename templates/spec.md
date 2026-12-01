# Feature Spec: {{FEATURE_NAME}}

Status: Draft | In review | Approved
Owner: {{TODO}}
Last updated: {{TODO}}

<!--
A spec describes WHAT and WHY, never HOW. No frameworks, tables, endpoints or class names here;
those belong in plan.md. Write for a reviewer who knows the product but not the code.
Mark every open question inline as [NEEDS CLARIFICATION: question]. `sdd check` fails while any remain
(except with --stage spec).
-->

## 1. Problem
{{TODO}} What is wrong or missing today, for whom, and how do we know? One short paragraph.

## 2. Goals
- {{TODO}} Outcome 1 (measurable if possible)

## 3. Non-goals
- {{TODO}} Things this feature deliberately will not do. Non-goals prevent scope creep by agents and humans.

## 4. Users and scenarios
### User stories
- As a {{TODO}}, I want {{TODO}}, so that {{TODO}}.

### Primary scenario
1. {{TODO}} Step-by-step, from the user's point of view.

### Edge cases
- {{TODO}} Empty input, duplicates, very large input, concurrent edits, offline, permission denied...

## 5. Functional requirements
<!-- One behaviour per requirement. Use "The system shall..." or EARS style ("When <trigger>, the system shall <response>"). IDs never change once assigned. -->
- **FR-001**: {{TODO}}
- **FR-002**: {{TODO}}

## 6. Non-functional requirements
- **NFR-001**: {{TODO}} Performance, security, privacy, accessibility, reliability. Make each one testable ("p95 under 200 ms for ...").

## 7. Acceptance criteria
<!-- Given/When/Then. Each references the requirement(s) it verifies. These become tests. -->
- **AC-001** (FR-001): Given {{TODO}}, when {{TODO}}, then {{TODO}}.
- **AC-002** (FR-002): Given {{TODO}}, when {{TODO}}, then {{TODO}}.

## 8. Key entities (optional)
- {{TODO}} Domain concepts and their important attributes, in plain language (no schema).

## 9. Open questions
- [NEEDS CLARIFICATION: {{TODO}} replace or delete this example]

## 10. Review checklist
- [ ] No implementation details (frameworks, APIs, schemas)
- [ ] Every requirement is testable and unambiguous
- [ ] Every FR has at least one acceptance criterion
- [ ] Edge cases and error behaviour are covered
- [ ] Non-goals are listed
- [ ] No [NEEDS CLARIFICATION] markers remain
