# LastSignal SOC 2 Type 1 Readiness

Public showcase for LastSignal's SOC 2 Type 1 readiness program. LastSignal is the AI security review practice of Phnoni LLC (getlastsignal.com), a one-person firm owned by Golamreza Phnoni. Public location: Nevada 89014, United States.

This repository is a **GRC case study**. It shows how a solo founder can design a Type 1-ready control program against the AICPA Trust Services Criteria for Security, collect evidence responsibly, and be honest about what is not done yet.

**Status: readiness in progress. No SOC 2 audit has been completed. LastSignal is not SOC 2 certified and does not claim a SOC 2 report.**

Documentation in this repository is licensed under [CC BY 4.0](LICENSE).

## Demo

A short walkthrough of this repository and the control framework is in [`demo/lastsignal-soc2-demo.mp4`](demo/lastsignal-soc2-demo.mp4) (about two minutes, 1280×720, with narration and on-screen captions). The script and storyboard are in [`demo/demo-script.md`](demo/demo-script.md).

## Scope

| Item | Decision |
|---|---|
| Report type | SOC 2 Type 1 (design of controls as of a point in time) |
| Trust Services Criteria | Security only (common criteria CC1–CC9) |
| Out of scope for this first report | Availability, Confidentiality, Processing Integrity, and Privacy, unless a later customer requirement adds them |
| In-scope system (vendor level) | The public LastSignal site and application, source control, identity and email, the payment processor, endpoints used to operate the service, and the vendors that support those systems |
| Operating model | One-person firm. Classic segregation of duties is not fully possible. Compensating controls are written into each area. |

Type 1 does not test operating effectiveness over a period of time. That is a Type 2 examination and is not part of this phase.

The official criteria are the AICPA *2017 Trust Services Criteria (With Revised Points of Focus – 2022)*: https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022

## Platform choice (not purchased)

Commercial compliance software is optional for readiness work and has **not been purchased**. No trial has been started and no vendor has been engaged from this repository.

**Recommendation when a platform is later approved:** **Vanta Essentials**, with a Drata quote collected before any contract is signed.

Why Vanta is the default:

- Documented integrations with the kinds of systems LastSignal uses, including source control (GitHub), Google identity/email, and LastSignal's production cloud host. Drata's public catalog, reviewed on 2026-12-06, listed GitHub, Google Workspace, and DigitalOcean, but not the current production host.
- A published production trial (typically five to seven days) whose work carries over if a subscription starts later.
- A well-known auditor partner network. The audit itself is a separate engagement with a licensed CPA firm.
- Strong recognition in GRC analyst hiring, which is one purpose of this case study.

Verified list prices (vendor AWS Marketplace listings, checked 2026-12-06; both vendors' own websites are quote-only):

- Vanta Essentials: $14,000 per 12 months, starting cost for 1–20 employees. Vanta also publishes a $1,000-off offer; other startup pricing is not published.
- Drata Foundation: $15,000 per 12 months for companies with 1–50 full-time employees.

Independent Type 1 auditor fees are separate. Published ranges for a small, Security-only exam commonly fall in a band of about $6,000–$15,000, but the fee is whatever a firm quotes after scoping.

Cheaper platforms exist (for example, Secureframe Fundamentals starting at $7,500/year on the vendor site, or a free open-source evidence tool plus a separate audit). They remain fallback options if software budget is the binding constraint.

Exact links, integration notes, and the full comparison live in the dated internal readiness plan written on 2026-12-06. Prices change; re-check before any purchase.

## Control framework

Policies and control descriptions are in [`docs/controls/`](docs/controls/). They are written for public use and do not include internal configuration, hostnames, account identifiers, or evidence.

| Area | TSC (Security) | Key controls | Evidence approach (Type 1) |
|---|---|---|---|
| Access control | CC6 | Unique identities, least privilege, MFA, endpoint protection, periodic access review | Point-in-time user lists, MFA and device settings, dated access-review record |
| Change management | CC8 | Protected production branch, pull-request review, deploy log, emergency-change path | Branch-protection settings, pull-request examples, deploy log |
| Vendor management | CC9 | Vendor inventory, risk tiering, annual review, subservice-organization disclosure | Inventory and review records; vendor public security documentation or reports obtained under appropriate terms |
| Incident response | CC7 | Written plan, severity and notification rules, incident log, tabletop exercise | Approved plan, tabletop minutes, incident or near-miss log |
| Policies and governance | CC1, CC2, CC5 | Compact, adopted policy pack; annual review | Dated policies and written adoption record |
| Risk assessment | CC3, CC9 | Risk register with treatments, reviewed at least annually or after material change | Dated register and review note |
| Asset inventory | CC6, CC7 | Current inventory of in-scope systems and data stores, with classification | Dated inventory and completeness sign-off |
| Security awareness | CC1, CC2 | Training and policy acknowledgment for everyone in the firm | Training record and signed acknowledgment |
| Backup and continuity | CC7, CC9 | Backups, a restore test, and a short continuity plan | Backup settings, dated restore-test result, one-page plan |
| Logging and monitoring | CC7 | Logging on in-scope systems, defined retention, a review cadence | Configuration, retention statement, review notes |

**One-person compensating controls** (used across the program): no direct changes to the protected production branch; a written pull-request checklist even when the same person opens and merges; a cooling-off period for higher-risk changes; MFA on privileged access; unique identities; dated, attested access reviews; an append-only or exported incident and exception log; and honest disclosure of the staffing model in the system description.

## Evidence approach

1. Describe the system and freeze scope before collecting screenshots.
2. Prefer system exports and configuration records over informal notes.
3. Date every artifact. Type 1 evidence should be close to the as-of date of the exam.
4. Redact secrets, customer data, account identifiers, and internal hostnames before any file leaves a private store.
5. Keep raw evidence in a private location. This repository ignores `evidence/` and `private/` and will not hold screenshots, exports, or credentials.
6. If a compliance platform is adopted later, use it to automate collection where a documented integration exists. Collect payment-processor and any other non-integrated evidence by hand.
7. Do not publish, share, or describe evidence in a way that would help someone abuse a control.

## Status and roadmap

**Now (2026-12-06):** Program opened. Scope chosen. Public control descriptions published in this local repository. Internal readiness plan and checklist written. No platform. No auditor. No Type 1 report.

**Next:** System description and inventories. Adopt the policy pack. Complete the first risk assessment. Then implement access, change, logging, incident response, backups, and training, and assemble a private evidence binder.

**Later, only with explicit approval:** Demos or a trial, written software and auditor quotes, a purchase decision, and a Type 1 engagement with a licensed CPA firm. A Type 2 observation window would follow only if customers need operating-effectiveness evidence.

See [PROGRESS.md](PROGRESS.md) for the dated log.

## What this repository is not

- It is not a SOC 2 report and not a certificate.
- It is not a complete evidence pack.
- It is not legal, audit, or certification advice. A licensed CPA firm issues a SOC 2 report; Phnoni LLC cannot attest to its own controls for that purpose.
