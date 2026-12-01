# Implementation Plan: Version history shows dates one day off

Spec: ./spec.md
Status: Approved

## 1. Summary
Format the full timestamp once, with the platform's locale-aware date-time formatter and the device time zone, instead of formatting date and time separately. FR-001 and FR-002 are both handled in one helper.

## 2. Technical context
- Change is limited to the history list's formatting helper and its tests.
- No data migration; stored timestamps are already UTC (non-goal to change them).

## 3. Constitution check
| Principle | How this plan complies | Exception |
| --- | --- | --- |
| Tests before done | AC-001 to AC-003 become unit tests with fixed time zones (NFR-001) | None |
| Small, reversible steps | One helper, one call site | None |

## 4. Design
- New helper `formatVersionTime(utcTimestamp, timeZone | null)` returns the localized date and time; when `timeZone` is null it formats in UTC and appends "UTC" (FR-002).
- The history list calls the helper instead of the two separate formatters (FR-001).

## 5. Requirement traceability
| Requirement | Design element | Test(s) |
| --- | --- | --- |
| FR-001 | formatVersionTime with device time zone | AC-001, AC-002 |
| FR-002 | UTC fallback with label | AC-003 |
| NFR-001 | Regression tests written first | AC-001 |
