# Tasks: Version history shows dates one day off

Spec: ./spec.md · Plan: ./plan.md

- [x] T001 [NFR-001, FR-001] Write failing tests for AC-001 and AC-002 with fixed time zones
- [x] T002 [FR-001] Implement formatVersionTime and use it in the history list (depends: T001)
- [ ] T003 [FR-002] Add the UTC fallback with label and a test for AC-003 (depends: T002)
- [ ] T004 [FR-001] Search for other places that format dates and times separately and list them (depends: T002)

## Notes
- T001: the test for AC-001 failed with "2026-11-21", confirming the bug.
