# Bug Spec: {{FEATURE_NAME}}

<!-- A lightweight spec for bugs. Copy into the bug's folder or issue. -->

## Observed behaviour
{{TODO}} What happens, with exact error messages, inputs and environment.

## Expected behaviour
{{TODO}} What should happen instead. Reference the original requirement if one exists.

## Reproduction
1. {{TODO}}

## Requirements for the fix
- **FR-001**: {{TODO}} The system shall ... (the corrected behaviour)
- **NFR-001**: The fix shall include a regression test that fails before the fix and passes after.

## Acceptance criteria
- **AC-001** (FR-001): Given {{TODO}}, when {{TODO}}, then {{TODO}}.

## Root cause (fill in after investigation)
{{TODO}}

## Tasks
- [ ] T001 [NFR-001] Write a failing regression test for the reproduction
- [ ] T002 [FR-001] Fix the root cause (depends: T001)
- [ ] T003 [FR-001] Check other call sites for the same bug (depends: T002)
