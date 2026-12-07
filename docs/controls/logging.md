# Logging and monitoring

**Trust Services Criteria:** CC7 (System Operations).

## Purpose

Record security-relevant events on in-scope systems, keep those records for a defined period, and review them often enough to notice something is wrong.

## Policy

1. In-scope systems produce logs for authentication, administrative actions, and other security-relevant events the platform makes available.
2. A retention period is defined and followed, subject to what the vendor plan allows.
3. Logs are protected against casual alteration. Access to logs is limited.
4. Logs are reviewed on a defined cadence. Notable findings are recorded and handled under incident response when they meet the incident definition.
5. LastSignal does not claim a twenty-four-hour security operations center.

## Controls

- Logging enabled on the application host, identity provider, and other in-scope tools that support it.
- A documented retention period and review cadence.
- Review notes, even when the note is "no notable events."

## One-person limits and compensating controls

There is no dedicated monitoring staff. Compensating controls are a calendar-based review, a short written note, and reliance on vendor-native alerts (for example, new-login or MFA alerts) rather than an unaffordable SIEM.

## Evidence (held privately, not in this repository)

Logging and retention settings, alert configuration, and dated review notes. Raw logs stay private and are redacted if an auditor needs a sample.
