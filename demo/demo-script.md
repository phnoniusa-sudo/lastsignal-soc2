# LastSignal SOC 2 Type 1 demo — script and storyboard

**Runtime target:** 1 minute 45 seconds to 2 minutes 15 seconds  
**Format:** 1280×720, H.264, on-screen captions, spoken narration  
**File:** [lastsignal-soc2-demo.mp4](lastsignal-soc2-demo.mp4)  
**Rebuild:** `python3 demo/build_demo.py` (requires Pillow, ffmpeg, and a local Piper voice if narration should be rebuilt)  
**Public-safety rules:** English only. No secrets, account identifiers, email addresses, phone numbers, hostnames, or street address. Do not say "adversarial testing," "virtual CISO," or "former CISO." Do not name an AI agent or assistant.

This is a walkthrough of the public showcase repository. It is not a SOC 2 report and not a certificate.

---

## Storyboard

### 1. Title — what this project is

**On screen:** LastSignal. SOC 2 Type 1 Readiness. Status: readiness in progress; no audit completed; not SOC 2 certified. Phnoni LLC. Public GRC case study.

**Caption:** Type 1 readiness in progress. No audit completed. Not SOC 2 certified.

**Narration:** This is LastSignal's SOC 2 Type 1 readiness program, the AI security review practice of Phnoni LLC. This is readiness work. No audit has been completed, and LastSignal is not SOC 2 certified.

### 2. What a Type 1 report covers

**On screen:** Type 1 is a point-in-time examination of control design. Criteria in scope: Security, common criteria CC1 through CC9. Out of scope for this first report: Availability, Confidentiality, Processing Integrity, and Privacy.

**Caption:** Type 1 examines control design at a point in time, against the Security criteria.

**Narration:** A Type 1 report examines control design at a point in time, against the A I C P A Trust Services Criteria for Security. Other criteria are out of scope for this first report.

### 3. Repository walkthrough

**On screen:** A terminal-style tree of the public repository: README, progress log, license, demo materials, and one Markdown file for each control area. A note that `evidence/` and `private/` are excluded by `.gitignore`.

**Caption:** Public repo: README, progress log, license, and control descriptions. Evidence stays private.

**Narration:** The public repository holds a README, a dated progress log, a license, and one control description for each area. Sensitive evidence is not stored here.

### 4. Control framework

**On screen:** The framework table. Four core areas are listed first: access control, change management, vendor management, and incident response. The essentials follow: policies, risk assessment, asset inventory, security awareness, backup and continuity, and logging.

**Caption:** Four core areas, plus the essentials a one-person firm still needs.

**Narration:** Four core areas lead the program: access control, change management, vendor management, and incident response, plus the essentials a one-person firm still needs.

### 5. Access control

**On screen:** Document view of `docs/controls/access-control.md`. Trust Services Criteria: CC6. Key controls: unique identities, least privilege, multi-factor authentication, protected endpoints, periodic access review.

**Caption:** Access control: unique identities, least privilege, MFA, and periodic review.

**Narration:** Access control: unique identities, least privilege, multi-factor authentication, protected endpoints, and a periodic access review.

### 6. Change management

**On screen:** Document view of `docs/controls/change-management.md`. Trust Services Criteria: CC8. Key controls: protected production branch, pull-request review, deploy log, emergency-change path.

**Caption:** Change management: protected branch, pull-request review, and a deploy log.

**Narration:** Change management: a protected production branch, pull-request review, a deploy log, and a recorded path for emergency changes.

### 7. Vendor management

**On screen:** Document view of `docs/controls/vendor-management.md`. Trust Services Criteria: CC9. Key controls: vendor inventory, risk tiers, annual review, subservice-organization disclosure.

**Caption:** Vendor management: inventory, risk tiers, annual review, subservice disclosure.

**Narration:** Vendor management: an inventory, risk tiers, at least an annual review of high-tier vendors, and disclosure of subservice organizations.

### 8. Incident response

**On screen:** Document view of `docs/controls/incident-response.md`. Trust Services Criteria: CC7. Key controls: written plan, severity and notification rules, incident log, yearly tabletop exercise.

**Caption:** Incident response: written plan, notification rules, log, and a yearly tabletop.

**Narration:** Incident response: a written plan, severity and notification rules, an incident log, and a yearly tabletop exercise.

### 9. Essentials

**On screen:** Six cards for policies, risk assessment, asset inventory, security awareness, backup and continuity, and logging, with their Security criteria mappings.

**Caption:** Essentials: policies, risk, inventory, awareness, backups, and logging.

**Narration:** The essentials complete the Security criteria: adopted policies, a risk register, an asset inventory, awareness training, backups with a restore test, and logging with a review cadence.

### 10. Evidence approach

**On screen:** Evidence rules, plus a `.gitignore` excerpt showing that `evidence/` and `private/` are never committed.

**Caption:** Evidence is private. Screenshots, exports, and credentials are never committed.

**Narration:** Evidence stays private. This repository ignores the evidence and private folders. Screenshots, exports, and credentials are never committed.

### 11. Tool choice

**On screen:** Recommended platform: Vanta Essentials, not purchased. Collect a Drata quote before any contract is signed. No trial started. No auditor engaged.

**Caption:** Vanta Essentials is recommended, not purchased. No auditor has been engaged.

**Narration:** When a platform is later approved, the recommended choice is Vanta Essentials, with a Drata quote collected first. No platform has been purchased, and no auditor has been engaged.

### 12. Progress log and close

**On screen:** Progress log entry dated December 6, 2026. Next steps: system description, inventories, policy pack, first risk assessment. Closing line: no SOC 2 report until a licensed CPA firm issues one.

**Caption:** Opened December 6, 2026. No SOC 2 report until a licensed CPA firm issues one.

**Narration:** Work opened on December sixth, twenty twenty-six. Next are the system description, inventories, policies, and the first risk assessment. LastSignal will not claim a SOC 2 report until a licensed CPA firm issues one.

---

## Notes for a rebuild

- Spoken "A I C P A" in scene 2 is deliberate, so the letters are clear in narration. On-screen text uses "AICPA."
- Scene durations follow the narration length, with a short pad at the start and end of each scene, then the full video is fit to the 1:45–2:15 target.
- Do not add customer data, internal diagrams, or live dashboard screenshots to this demo.
