# Boda-Mesh validation and field-readiness checklist

This checklist is a controlled handover from the software prototype to hardware and pilot validation. It is not evidence that any physical test or approval has already occurred.

## Gate 0 — stakeholder and regulatory readiness

- [ ] Confirm the exact logistics workflow with clinic and hospital staff; identify the message owner and who acts on a received report.
- [ ] Obtain facility leadership approval and agree a named pilot supervisor.
- [ ] Confirm with Uganda Communications Commission (UCC) the applicable equipment type-approval, spectrum, frequency, power, antenna and operating-condition requirements for the exact selected radio module and configuration.
- [ ] Check the exact device/model against UCC's published type-approval register and obtain the manufacturer's conformity documents and RF/EMC test evidence.
- [ ] Ask UCC to classify the exact module/configuration. The UCC Type Approval Framework dated 15 March 2022 says type approval applies to radio-frequency equipment, including ISM equipment, before import/use/sale. Its Annex III distinguishes license-exempt SRDs from restricted SRDs; it describes restricted SRDs as devices up to 25 mW using licensed spectrum and says prior authorization is required before type approval, including restricted SRDs in ISM bands. Do not assume a generic LoRa/ISM label settles the classification.
- [ ] Ask whether provisional type approval is suitable for a trial or demonstration. The published framework describes provisional approval for trial/testing/demonstration/research/exhibition, normally up to 120 days with a possible extension of up to a further 120 days, subject to its conditions.
- [ ] Record UCC's written response on whether any separate spectrum authorization, licence or exemption applies to the intended frequency, output power/EIRP, antenna and operating mode.
- [ ] Record the selected module, firmware, antenna, power settings, configuration and any required approvals before transmitting.
- [ ] Agree rider participation, consent, safety responsibilities and a no-distraction rule: no handling devices while riding.
- [ ] Define data minimisation, retention, access control, incident reporting and a deletion process. Do not use patient-identifiable data.
- [ ] Document the existing reporting workflow and baseline before comparing performance.
- [ ] Agree an existing-process fallback. Boda-Mesh is not an emergency communications channel and must not replace current reporting.

**Gate decision:** No radio transmission or live-facility pilot until the relevant approvals, facility permissions and safety controls are documented.

## Gate 1 — bench and software-to-device integration

- [ ] Verify message creation and schema validation on each device.
- [ ] Verify durable queue survives power loss and restart.
- [ ] Verify duplicate message IDs do not create duplicate application records.
- [ ] Verify altered content reusing an existing ID is rejected.
- [ ] Verify expiry and hop-limit behavior at the device boundary.
- [ ] Verify acknowledgement is issued only after durable next-hop or destination persistence, as applicable.
- [ ] Verify retries do not lose or silently duplicate messages.
- [ ] Verify gateway buffering and recovery when the dashboard/application is unavailable.
- [ ] Verify backup and restore of gateway data.
- [ ] Verify device identity, authenticated encryption, key provisioning, rotation, revocation and recovery have been independently reviewed before any sensitive operational data is used.

Record each test with a unique ID, date, operator, hardware/software versions, configuration, expected result, observed result, evidence/log location, pass/fail and corrective action.

## Gate 2 — controlled radio and route tests

Only use equipment and configurations confirmed as compliant for the intended test.

- [ ] Bench-test radio link between two stationary nodes.
- [ ] Measure packet delivery, retries, RSSI/SNR, airtime and transfer time.
- [ ] Repeat under representative obstruction and interference conditions.
- [ ] Test node discovery/contact and store-carry-forward handover.
- [ ] Test a controlled route with a stationary receiver; do not begin with a live health workflow.
- [ ] Record route, distance, environment, weather where relevant, device placement and antenna orientation.
- [ ] Measure battery runtime under the actual duty cycle.
- [ ] Test loss, delay, duplicate delivery, device restart and out-of-range recovery.
- [ ] Define numeric pass thresholds with technical and facility stakeholders before testing; do not infer thresholds from marketing specifications.

## Gate 3 — supervised limited pilot

- [ ] Begin with one participating clinic, one receiving hospital gateway and a small consenting rider cohort.
- [ ] Start with synthetic messages, then use only approved non-patient logistics data.
- [ ] Run alongside existing reporting procedures, never as the sole channel.
- [ ] Train all participants and provide a named support contact.
- [ ] Log message creation, collection, relay, gateway receipt and application commit timestamps.
- [ ] Track failed, delayed, expired and duplicate messages and document how staff handled each.
- [ ] Stop the pilot if safety, privacy, data integrity or operational continuity is at risk.

## Gate 4 — evaluation and decision

Report, with sample size and test conditions:

- Delivery success rate and median / 90th-percentile end-to-end delay.
- Per-link transfer success, retry counts, duplicates and expired messages.
- Device uptime, battery runtime, maintenance events and downtime.
- Rider participation and operational burden.
- Full equipment, connectivity, maintenance, replacement and staff-time costs.
- Comparison against the recorded baseline.

Do not claim stockout reduction, improved patient outcomes, cost savings or production readiness unless those outcomes have been measured with an appropriate method and sufficient evidence.

## Test record template

| Field | Entry |
|---|---|
| Test ID / date | |
| Gate / test objective | |
| Operator / witness | |
| Hardware / firmware versions | |
| Configuration / environment | |
| Expected result / agreed threshold | |
| Observed result | |
| Evidence or log reference | |
| Pass / fail / blocked | |
| Issue / corrective action / owner | |
| Sign-off | |

## Current status

The current repository contains an application-layer logical software prototype and synthetic browser simulation. No physical LoRa transmission, radio-range result, battery-runtime result, UCC approval, facility approval or supervised pilot result is asserted by this checklist.


## Regulatory references

- UCC, [Type Approval Application](https://www.ucc.co.ug/type-approval-application/) — application process, published fees and notice to secure type approval before importing, installing or operating applicable equipment.
- UCC, [Framework on Type Approval of Communications Equipment in Uganda (15 March 2022)](https://www.ucc.co.ug/wp-content/uploads/2023/10/TYPE-APPROVAL-FRAMEWORK-FOR-COMMUNICATIONS-EQUIPMENT-IN-UGANDA.pdf) — scope, device classifications, provisional approval and Annex III SRD categories.
- UCC, [Spectrum management](https://www.ucc.co.ug/spectrum/) — spectrum allocation, licensing and technical resources.

These sources do not determine the regulatory status of an unspecified Boda-Mesh module. Obtain UCC guidance for the exact manufacturer, model, frequency, power/EIRP, antenna and operating mode before procurement or transmission.
