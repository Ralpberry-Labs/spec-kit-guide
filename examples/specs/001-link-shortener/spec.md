# Feature Spec: Link shortener

Status: Approved
Owner: Example team
Last updated: 2026-12-01

## 1. Problem
Our team pastes long, tracking-heavy URLs into chat and docs. They break across lines and are hard to read aloud. We want short, memorable links on our own domain, with basic click counts, without sending data to a third-party service.

## 2. Goals
- Anyone on the team can create a short link in under 10 seconds.
- Short links redirect reliably and quickly.
- Owners can see how many times a link was used.

## 3. Non-goals
- Public sign-up or use by people outside the team.
- Detailed analytics (geography, referrers, devices).
- Editing the destination of an existing link (create a new one instead).
- QR codes.

## 4. Users and scenarios
### User stories
- As a team member, I want to shorten a URL, so that I can share a clean link.
- As a team member, I want to choose a custom alias, so that the link is memorable.
- As a link owner, I want to see a click count, so that I know whether people used it.

### Primary scenario
1. A signed-in team member pastes a long URL and optionally types an alias.
2. The system shows the short link, ready to copy.
3. Anyone who opens the short link is redirected to the original URL.
4. The owner opens their link list and sees click counts.

### Edge cases
- The URL is not http or https, or is malformed.
- The requested alias is taken, reserved, or contains invalid characters.
- The short link does not exist or has expired.
- The same URL is shortened twice.

## 5. Functional requirements
- **FR-001**: The system shall create a short link for any valid http or https URL submitted by a signed-in team member.
- **FR-002**: When no alias is given, the system shall generate a random 7-character alias using letters and digits.
- **FR-003**: When a custom alias is given, the system shall accept it only if it is 3 to 30 characters of letters, digits or hyphens, not reserved, and not already in use.
- **FR-004**: When anyone requests an existing short link, the system shall redirect to the original URL.
- **FR-005**: When a short link does not exist or has expired, the system shall show a "link not found" page with status 404.
- **FR-006**: The system shall count each redirect and show the total to the link's owner.
- **FR-007**: The owner shall be able to set an optional expiry date when creating a link.

## 6. Non-functional requirements
- **NFR-001**: Redirects shall complete with a server-side p95 latency under 50 ms at 100 requests per second.
- **NFR-002**: Only signed-in team members can create links or view counts; redirects are public.
- **NFR-003**: The system shall not store the IP address or user agent of people who click links.

## 7. Acceptance criteria
- **AC-001** (FR-001): Given a signed-in member, when they submit "https://example.com/a?b=c", then a short link is created and shown.
- **AC-002** (FR-001): Given a signed-in member, when they submit "ftp://example.com" or "not a url", then they see a validation error and no link is created.
- **AC-003** (FR-002): Given no alias, when a link is created, then its alias is 7 characters from [A-Za-z0-9].
- **AC-004** (FR-003): Given the alias "team-offsite" is free, when a member requests it, then the link uses it; when a second member requests it, then they see "alias already in use".
- **AC-005** (FR-003): Given the reserved alias "admin", when a member requests it, then they see "alias not allowed".
- **AC-006** (FR-004): Given an existing link, when anyone opens it, then they receive a redirect to the original URL.
- **AC-007** (FR-005, FR-007): Given a link that expired yesterday, when anyone opens it, then they see the not-found page with status 404.
- **AC-008** (FR-006): Given a link opened 3 times, when the owner views their links, then the count shows 3.
- **AC-009** (NFR-002): Given a visitor who is not signed in, when they try to create a link, then they are asked to sign in.

## 8. Key entities
- **Link**: alias, destination URL, owner, created time, optional expiry, click count.

## 9. Open questions
None remaining. (Resolved: redirect status will be decided in the plan; duplicates of the same URL are allowed and get separate aliases.)
