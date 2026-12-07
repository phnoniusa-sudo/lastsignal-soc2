# Change management

**Trust Services Criteria:** CC8 (Change Management).

## Purpose

Make production changes reviewable, traceable, and reversible, even when a single person performs the work.

## Policy

1. Production changes to in-scope systems follow a defined path. Direct unlogged changes to the protected production branch are not allowed in the normal process.
2. Each change has a reason, a risk note, a test or review note, and a rollback idea, recorded before the change is released.
3. Emergency changes are allowed to contain an incident or a serious defect. They are logged after the fact, with the reason and the follow-up.
4. Dependencies and vendor-side changes that materially affect the service are noted in the change or vendor record.
5. Security-relevant issues discovered in source code or dependencies are tracked to a decision (fix, accept, or mitigate).

## Controls

- Protected production branch and required pull requests.
- A pull-request template covering reason, risk, test evidence, and rollback.
- A deploy log with date, change reference, and result.
- An emergency-change procedure that requires a follow-up record.

## One-person limits and compensating controls

Independent peer review by a second employee is not available. LastSignal does not invent a second reviewer. Compensating controls are a mandatory self-review checklist, a cooling-off period before merging higher-risk changes, automated tests where they exist, and a complete deploy log. A trusted external reviewer may be invited for unusually high-risk changes; that is optional and is recorded when it happens.

## Evidence (held privately, not in this repository)

Branch-protection settings, representative pull requests, the deploy log, and any emergency-change records.
