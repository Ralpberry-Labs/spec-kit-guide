# Implementation Plan: {{FEATURE_NAME}}

Spec: ./spec.md
Status: Draft | Approved

<!--
The plan describes HOW, within the constitution's constraints. Reference requirement IDs (FR-001)
so every design decision traces back to the spec. Keep it as short as the feature allows.
-->

## 1. Summary
{{TODO}} Two or three sentences: the approach in plain words.

## 2. Technical context
- Language / runtime: {{TODO}}
- Key dependencies (existing or new, with reason): {{TODO}}
- Storage: {{TODO}}
- Testing approach: {{TODO}}
- Constraints from the constitution that shape this design: {{TODO}}

## 3. Constitution check
| Principle | How this plan complies | Exception (with justification) |
| --- | --- | --- |
| {{TODO}} | | |

## 4. Research and decisions
<!-- One entry per real decision. Link sources you consulted. -->
- **Decision**: {{TODO}}
  - Options considered: {{TODO}}
  - Chosen because: {{TODO}}

## 5. Design
### Components
- {{TODO}} Component, responsibility, which FRs it serves.

### Data model
- {{TODO}} Entities, fields, constraints, indexes, migrations.

### Interfaces
- {{TODO}} Function signatures, CLI commands, HTTP endpoints or events, with request/response examples.

### Error handling
- {{TODO}} What can fail, and what the user sees.

## 6. Requirement traceability
| Requirement | Design element | Test(s) |
| --- | --- | --- |
| FR-001 | {{TODO}} | {{TODO}} |

## 7. Risks and mitigations
- {{TODO}}

## 8. Rollout
- {{TODO}} Feature flag, migration order, backward compatibility, rollback.
