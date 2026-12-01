# Project Constitution

<!--
The constitution holds the rules that apply to EVERY feature. Agents read it before
specifying, planning or implementing. Keep it short (one page), concrete and testable.
Change it deliberately, with a dated entry in the amendment log.
-->

## 1. Product principles
- {{TODO}} Who the product is for, in one sentence.
- {{TODO}} The one or two qualities we never trade away (for example: "works offline", "no data leaves the device").

## 2. Engineering principles
- **Simplicity first.** Prefer the standard library and existing dependencies. A new dependency needs a written reason in the plan.
- **Tests before done.** Every functional requirement has at least one automated test. A task is not done until its tests pass.
- **Small, reversible steps.** Each task leaves the main branch releasable.
- **Explicit over clever.** Readable code beats short code.
- {{TODO}} Add or remove principles to fit this project.

## 3. Technical constraints
- Languages and versions: {{TODO}}
- Frameworks and key libraries: {{TODO}}
- Supported platforms and browsers: {{TODO}}
- Data storage: {{TODO}}
- Hosting and deployment: {{TODO}}

## 4. Quality bars
- Lint, format and type-check commands that must pass: {{TODO}}
- Test command: {{TODO}}
- Performance budgets (for example p95 latency, bundle size): {{TODO}}
- Accessibility target (for example WCAG 2.2 AA): {{TODO}}
- Security rules (for example "no secrets in code", "all input validated at the boundary"): {{TODO}}

## 5. Agent rules
- Read this file, the feature's spec.md and plan.md before writing code.
- Never change spec.md silently. If implementation reveals a problem, stop and propose a spec change.
- Work one task at a time, in tasks.md order, unless a task is marked [P].
- After each task: run the tests, tick the checkbox, and note anything surprising under "Notes" in tasks.md.
- Ask before adding dependencies, changing public APIs, or touching files outside the plan.

## Amendment log
| Date | Change | Reason |
| --- | --- | --- |
| {{TODO}} | Initial version | |
