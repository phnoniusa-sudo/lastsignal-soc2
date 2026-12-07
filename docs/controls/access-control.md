# Access control

**Trust Services Criteria:** CC6 (Logical and Physical Access Controls), with supporting points in CC5.

## Purpose

Limit access to LastSignal systems and data to the people and services that need it, and only for as long as they need it.

## Policy

1. Every person and every service uses a unique identity. Shared passwords and shared admin logins are not used.
2. Privileged and remote access requires multi-factor authentication wherever the vendor supports it.
3. Access is granted on least privilege. Admin rights are the exception, not the default.
4. Credentials are stored in a password manager. Credentials are not placed in source control, tickets, or chat.
5. Endpoints used to operate the service use full-disk encryption, an automatic screen lock, and current security updates.
6. Access is reviewed on a defined cadence. Unused or excessive access is removed when it is found.
7. A break-glass path exists for account recovery. It is documented, protected, and reviewed.
8. When a person or a vendor relationship ends, access is revoked promptly. In a one-person firm this still applies to contractors, temporary helpers, and deactivated vendor users.

## Controls

- MFA enabled on identity, source control, cloud hosting, email, and the payment processor.
- Named user accounts only; service accounts separated from human accounts and inventoried.
- Periodic access review of every in-scope tool, recorded in writing.
- Endpoint protection as described above, attested for each device in scope.
- Secrets stored outside the application repository, with rotation after suspected exposure.

## One-person limits and compensating controls

The same person is often the only administrator and the only reviewer. LastSignal discloses this in the system description. Compensating controls are a written access-review attestation with dated exports or screenshots, MFA on every privileged path, a separately protected break-glass method, and no standing shared accounts.

## Evidence (held privately, not in this repository)

Current user lists, MFA and device settings, the latest access-review record, and a description of the break-glass method that does not reveal the secret itself.
