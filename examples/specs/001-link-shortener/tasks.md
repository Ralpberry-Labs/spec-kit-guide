# Tasks: Link shortener

Spec: ./spec.md · Plan: ./plan.md

## Phase 1: Setup
- [x] T001 [NFR-003] Create the `links` table migration with no visitor columns
- [x] T002 [P] [NFR-002] Protect /links routes with the existing SSO middleware (depends: T001)

## Phase 2: Tests first
- [x] T003 [P] [FR-002, FR-003] Write unit tests for alias generation and validation (AC-003, AC-004, AC-005) (depends: T001)
- [ ] T004 [P] [FR-001, FR-004, FR-005, FR-007] Write integration tests for create and redirect flows (AC-001, AC-002, AC-006, AC-007) (depends: T001)

## Phase 3: Core implementation
- [ ] T005 [FR-002, FR-003] Implement aliases.generate() and aliases.validate() until T003 passes (depends: T003)
- [ ] T006 [FR-001, FR-007] Implement POST /links with URL, alias and expiry validation (depends: T004, T005)
- [ ] T007 [FR-004, FR-005] Implement GET /{alias} with 302 redirect and 404 page (depends: T004, T001)
- [ ] T008 [FR-006] Increment the click counter on redirect and add GET /links owner list (AC-008) (depends: T007)

## Phase 4: Verification
- [ ] T009 [NFR-001] Load test redirects at 100 req/s and record p95 (depends: T007)
- [ ] T010 [NFR-002] Verify AC-009: anonymous users cannot create links (depends: T002, T006)

## Notes
- T003: reserved alias list lives in `aliases.py` (admin, api, links, login, static).
