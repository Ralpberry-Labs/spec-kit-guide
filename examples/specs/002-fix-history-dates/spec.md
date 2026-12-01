# Bug Spec: Version history shows dates one day off

Status: Approved
Owner: Example team
Last updated: 2026-12-01

## 1. Problem
Users west of UTC see version history entries dated one day earlier than when they made the change, for edits made in the evening. Support received reports from users in the Americas. Timestamps are stored correctly in UTC; the bug is in display.

## 2. Goals
- Version history shows the date and time in the user's own time zone.

## 3. Non-goals
- Changing how timestamps are stored.
- A setting to choose a different time zone than the device's.

## 4. Users and scenarios
### Reproduction
1. Set the device time zone to America/Los_Angeles.
2. Edit a note at 18:30 local time on 2026-11-20 (02:30 UTC on 2026-11-21).
3. Open **More > Version history**: the entry shows 2026-11-21 instead of 2026-11-20.

### Edge cases
- Users east of UTC editing shortly after midnight.
- Daylight saving time changes.
- Devices with no time zone information (fall back to UTC and label it).

## 5. Functional requirements
- **FR-001**: The system shall display version history timestamps converted to the device's time zone, including the date.
- **FR-002**: When the device time zone is unavailable, the system shall display UTC and label the time "UTC".

## 6. Non-functional requirements
- **NFR-001**: The fix shall include a regression test that fails before the fix and passes after it.

## 7. Acceptance criteria
- **AC-001** (FR-001): Given the device time zone America/Los_Angeles and a version saved at 2026-11-21T02:30:00Z, when the user opens version history, then the entry shows 2026-11-20 18:30.
- **AC-002** (FR-001): Given the device time zone Asia/Tokyo and a version saved at 2026-11-20T15:30:00Z, when the user opens version history, then the entry shows 2026-11-21 00:30.
- **AC-003** (FR-002): Given no device time zone, when the user opens version history, then times are shown in UTC with the label "UTC".

## 8. Root cause
The history list formats the stored UTC timestamp with a date-only formatter that ignores the time zone, while the time part is converted separately.

## 9. Open questions
None.
