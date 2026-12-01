# Implementation Plan: Link shortener

Spec: ./spec.md
Status: Approved

## 1. Summary
A small web service with one table. Creation and listing sit behind the team's existing single sign-on; redirects are public and served by a single indexed lookup plus an atomic counter update.

## 2. Technical context
- Language / runtime: Python 3.12
- Key dependencies: the web framework already used by our internal tools (no new dependencies)
- Storage: PostgreSQL (existing shared instance), new table `links`
- Testing approach: unit tests for alias rules; integration tests for the HTTP flows using the framework's test client

## 3. Constitution check
| Principle | How this plan complies | Exception |
| --- | --- | --- |
| Simplicity first | One table, no cache, no new dependencies | None |
| Tests before done | Each AC maps to a test (see traceability) | None |
| Privacy | No click metadata stored (NFR-003) | None |

## 4. Research and decisions
- **Decision**: redirect status code
  - Options considered: 301 (permanent, cached by browsers), 302 (temporary), 307/308.
  - Chosen: 302, because browsers cache 301 responses, which would hide clicks from the counter (FR-006) and keep redirecting after expiry (FR-007).
- **Decision**: counting clicks
  - Options considered: insert a row per click; increment a counter column.
  - Chosen: `UPDATE links SET clicks = clicks + 1` in the redirect handler; it is atomic, cheap, and stores no visitor data (NFR-003).

## 5. Design
### Components
- `aliases.py`: generate and validate aliases (FR-002, FR-003).
- `links_repo.py`: create, find, increment (FR-001, FR-004, FR-006).
- HTTP routes: `POST /links`, `GET /links` (owner list), `GET /{alias}` (redirect).

### Data model
- `links(alias TEXT PRIMARY KEY, url TEXT NOT NULL, owner TEXT NOT NULL, created_at TIMESTAMPTZ NOT NULL DEFAULT now(), expires_at TIMESTAMPTZ NULL, clicks BIGINT NOT NULL DEFAULT 0)`
- Index on `owner` for the list page.

### Interfaces
- `POST /links` with JSON `{"url": "...", "alias": "optional", "expires_at": "optional ISO 8601"}` returns `201` with `{"short_url": "...", "alias": "..."}`, or `422` with field errors, or `409` if the alias is taken.
- `GET /{alias}` returns `302` with `Location`, or `404` with the not-found page.

### Error handling
- Validation errors list each field and reason. Database unavailability returns `503` on creation and the not-found page is never shown for a database error.

## 6. Requirement traceability
| Requirement | Design element | Test(s) |
| --- | --- | --- |
| FR-001 | POST /links, URL validation | AC-001, AC-002 |
| FR-002 | aliases.generate() | AC-003 |
| FR-003 | aliases.validate(), unique key | AC-004, AC-005 |
| FR-004 | GET /{alias} | AC-006 |
| FR-005 | GET /{alias} not-found path | AC-007 |
| FR-006 | clicks counter, GET /links | AC-008 |
| FR-007 | expires_at column and check | AC-007 |
| NFR-001 | primary-key lookup, no joins | load test |
| NFR-002 | SSO middleware on /links routes | AC-009 |
| NFR-003 | no visitor columns | schema review |

## 7. Risks and mitigations
- Alias collisions for random aliases: 62^7 combinations; retry generation up to 5 times on a unique-key conflict.
- Open redirect abuse: only team members can create links; log creator for each link.

## 8. Rollout
- Ship behind the existing internal-tools login. Migration only adds a table, so rollback is dropping it.
