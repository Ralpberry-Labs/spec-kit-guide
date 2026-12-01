# Tasks: {{FEATURE_NAME}}

Spec: ./spec.md · Plan: ./plan.md

<!--
Format: - [ ] T001 [P] [FR-001, FR-002] Short imperative description (depends: T000)
- IDs are stable; never renumber.
- [P] means the task can run in parallel with other [P] tasks (different files, no shared state).
- Every FR/NFR must be covered by at least one task. `sdd check` verifies this.
- Each task should be finishable and testable in one sitting (roughly under an hour of agent work).
- Tests come first or in the same task as the code they verify.
-->

## Phase 1: Setup
- [ ] T001 [FR-001] {{TODO}} Set up module skeleton and test scaffolding

## Phase 2: Tests first
- [ ] T002 [P] [FR-001] {{TODO}} Write failing tests for AC-001 (depends: T001)

## Phase 3: Core implementation
- [ ] T003 [FR-001] {{TODO}} Implement ... until AC-001 tests pass (depends: T002)

## Phase 4: Integration and polish
- [ ] T004 [FR-002] {{TODO}} ... (depends: T003)

## Notes
<!-- Agents: record surprises, decisions and follow-ups here as you work. -->
