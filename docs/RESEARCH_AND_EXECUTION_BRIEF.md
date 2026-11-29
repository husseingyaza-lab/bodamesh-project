# Boda-Mesh: Research and Pilot Execution Brief
**Brahman Innovation Workshop, Cairo | 30 November 2026 | Working version 1.0**

## Executive summary
Boda-Mesh is an early-stage Uganda-focused proposal for a complementary store-carry-forward transport layer for selected non-patient-identifiable healthcare logistics messages when connectivity is intermittent. A clinic node stores a message, a participating motorcycle node collects and carries it, and a hospital gateway receives and commits it locally. It is not a real-time emergency channel and is not intended to replace approved health information systems.

The current `software-prototype` branch contains a Python application-layer prototype: versioned JSON messages, UUID identifiers, expiry/priority/hop metadata, SQLite-backed queues, logical clinic/rider/hospital roles, a deterministic software demo, local API/dashboard foundation and HMAC-SHA256 helper. HMAC provides integrity/authentication, not encryption. This code does not transmit over LoRa. Firmware, radio integration, security hardening, regulatory review and field performance remain to be demonstrated.

## 1. Uganda problem evidence
The Uganda Communications Commission (UCC) Annual Communications Sector Report 2024 states that, as of July 2024, telecom networks covered **56.5% of Uganda’s land area and 76% of the population**. This supports the general point that geographic coverage is not universal; it does not prove that a particular facility lacks connectivity.

Uganda’s Ministry of Health National Immunisation Strategy 2024–2028 documents irregular and insufficient last-mile vaccine deliveries from district vaccine stores to health facilities. It also says paper-based vaccine stock books/cards do not provide managers with real-time stock status and describes the lack of a reliable standalone logistics management information system for end-to-end visibility in the EPI supply chain. These are EPI-specific findings and must not be generalized to every commodity, facility or national information system.

The Ministry’s National Health Products Traceability Strategy 2024/25–2028/29 identifies limited visibility of medicines and health commodities as a contributor to stock-outs, wastage and circulation of substandard/counterfeit products. Boda-Mesh must be positioned as a possible complementary transport mechanism, not a substitute for national traceability or LMIS initiatives.

## 2. Technical positioning and state of the art
Delay-Tolerant Networking (DTN) and opportunistic networking address communication where a continuous end-to-end path does not exist. Store-carry-forward allows an intermediate node to store a message, carry it while moving, then forward it when a suitable contact becomes available. Research has explored public transport as data mules for rural connectivity, rural opportunistic communications, low-energy LoRa healthcare architectures and healthcare data-mule networks. These precedents establish that the general networking pattern is known; Boda-Mesh should not claim to have invented DTN or data mules.

The project-specific hypothesis to investigate is whether motorcycle mobility can support a carefully constrained healthcare-logistics workflow in which small, non-patient-identifiable messages are durably stored, relayed with bounded lifetime/hops, deduplicated and acknowledged only after destination application commit. The value and novelty must be established through literature review, workflow discovery and pilot evidence—not assumed.

## 3. Proposed workflow
1. Clinic staff create a stock/logistics report through a local interface.
2. Clinic node validates and stores the message durably.
3. When a rider node is nearby, nodes exchange message identifiers and transfer missing messages.
4. Rider node stores the accepted message and carries it.
5. Receiving gateway validates and durably persists the complete message.
6. Hospital-side application commits the record and returns an authenticated acknowledgement.
7. Sender copies are retained or removed according to an agreed acknowledgement and retention policy.

A radio frame received is not the same as a hospital application commit. Count end-to-end delivery only after the destination application durably commits the message and issues an acknowledgement.

## 4. Implemented software groundwork
The repository currently includes:
- Versioned JSON message envelope with UUID, type, origin/destination, timestamps/expiry, priority and hop metadata.
- SQLite-backed durable message queue and duplicate-ID handling.
- Logical ClinicNode, MotorcycleNode and HospitalNode classes.
- Synthetic clinic → motorcycle → hospital software demonstration.
- Local dashboard/API foundation with health, record listing and message ingestion endpoints.
- HMAC-SHA256 integrity/authentication helper.
- Automated unit tests covering logical transfer, duplicate rejection, expiry, hop limits, HMAC integrity, persistence acknowledgement and negative quantity validation.
- Documentation for architecture, protocol, security/privacy, hardware selection, firmware integration, pilot plan and demo runbook.
- A standalone interactive HTML simulation in `demo/interactive-simulation.html`.

**Maturity boundary:** the Python and browser demonstrations model application-layer logic. They are not LoRa firmware, do not perform real radio discovery/transmission, and do not prove range, throughput, reliability, battery life, route availability, user acceptance or supply-chain impact. The browser simulation is illustrative only. HMAC is not encryption.

## 5. First use case and data boundary
Start with non-patient-identifiable stock/logistics metadata only. The workshop simulation uses synthetic ORS data: 18 packs on hand, illustrative reorder threshold 25, request 40 packs. This is fictional demo data, not a real facility record or evidence of shortage.

Exclude patient names, numbers, diagnoses, clinical notes, images, prescriptions and clinical decision support. Do not use Boda-Mesh as an emergency channel. Keep existing reporting and supply-chain processes in place during any pilot. A human recipient remains responsible for interpreting and acting on a report.

## 6. Security, privacy and governance
The current HMAC helper provides integrity/authentication only. A production design would need a reviewed authenticated-encryption scheme (AEAD), unique device identities, per-device keys, secure provisioning, rotation and revocation, replay protection, role-based access, audit logs, data retention/deletion, secure backups, software update procedures, lost-device response and threat modelling. Rider nodes should not browse facility report contents unless specifically approved. Optional GNSS tracking requires explicit consent, purpose limitation and strict retention.

Begin with synthetic data, then move to approved non-patient logistics data only after facility governance and security review. Do not claim security certification, legal compliance or production readiness based on the current code.

## 7. Hardware and Uganda regulatory path
Do not purchase or operate radio hardware on the assumption that a module’s frequency label or advertised range guarantees legality or performance. UCC states that type approval authorizes communications equipment for sale, distribution, import or use in Uganda. UCC spectrum guidance lists designated bands and technical conditions; the exact selected module, band, power, antenna gain, duty-cycle and conformity requirements must be checked with UCC before import, installation or operation. Obtain guidance for the specific equipment/configuration and pilot context.

Hardware categories to assess after regulatory screening: clinic microcontroller/radio/antenna/non-volatile storage/local input/power; rider microcontroller/radio/antenna/persistent storage/fused protected vehicle power/backup battery/enclosure; hospital radio/gateway/local network/persistent storage. Final bill of materials and battery sizing must follow measured current draw and site/route requirements. No total cost or “zero recurring cost” claim is validated.

## 8. Staged execution plan
**Stage 0 — workflow and governance discovery:** Interview health workers and supply-chain personnel; map current reporting; identify useful message types, recipients, acceptable delay, existing digital systems and pilot permissions. Baseline current reporting delay, staff time and cost.

**Stage 1 — software hardening:** Add schema compatibility tests, message inventory exchange, retry/backoff and bounded replication, power-loss/restart tests, transactional acknowledgement semantics, dashboard access controls, audit trail, backup/restore tests and threat modelling. Use synthetic data.

**Stage 2 — bench hardware:** Select UCC-reviewed hardware; build one clinic node, one rider node and one gateway. Verify durable storage, duplicate rejection, expiry, corrupt-frame rejection, authentication, low-voltage handling, power-interruption recovery and gateway offline behaviour.

**Stage 3 — controlled radio and route tests:** Measure packet delivery, RSSI/SNR, airtime, retries, transfer time, contact duration, message age and power consumption in controlled settings and representative routes. Do not infer field range from vendor claims.

**Stage 4 — supervised parallel pilot:** Begin with one clinic, one receiving facility and a small consenting rider cohort. Run alongside existing reporting. Use approved non-patient logistics data only. Define stop conditions and incident/escalation process. Do not rely on this network for urgent clinical communication.

**Stage 5 — evaluation and scale decision:** Compare results with baseline and pre-agreed acceptance thresholds. Decide whether to iterate, stop or expand; do not scale based only on a successful demo.

## 9. Pilot metrics
- End-to-end delivery rate: destination application commit plus acknowledgement / messages created.
- Median and 90th-percentile end-to-end delay.
- Per-hop success rate, retry count, duplicate count and expired-message count.
- Contact opportunities per route and contact duration.
- RSSI/SNR and airtime for each tested link.
- Device uptime, battery runtime, energy per message and recovery after outage.
- Staff time, workflow disruption, user acceptance and operational burden.
- Full cost: hardware, antennas, enclosures, power, installation, regulatory approval/conformity if applicable, maintenance, replacement, training, rider coordination, governance and support.
- Independently measured downstream outcomes where appropriate. Do not claim reduced stockouts without suitable evaluation evidence.

## 10. Risks and mitigations
- No rider contact/unpredictable routes: map routes, model contact probability, retain queues and define expiry; do not promise real-time delivery.
- Radio interference/obstructions: controlled tests and measured link budgets; stay within UCC rules.
- Message loss/duplicates: durable queues, idempotency, authenticated acknowledgements, bounded retries and power-loss testing.
- Privacy/security exposure: non-patient data only, data minimisation, encryption, device identity, access controls and incident response.
- Operational burden: co-design with health workers and riders; test usability and consent/compensation arrangements.
- Regulatory non-compliance: verify exact device/configuration with UCC before procurement and field use.
- Cost escalation: build a lifecycle cost model; avoid “zero cost” claims.
- Duplication of existing systems: integrate only with permission and position the prototype as a complementary transport path.

## 11. Workshop requests
1. Technical mentor to review DTN/LoRa architecture, acknowledgement semantics and radio integration.
2. Health logistics partner to validate a narrow workflow and data model.
3. Advice on UCC equipment approval and lawful operating parameters for candidate hardware.
4. Controlled bench-testing environment and hardware procurement guidance.
5. Supervised pilot site and a small consenting rider cohort after governance approval.

## References
1. UCC Annual Communications Sector Report 2024 (coverage as of July 2024): https://infohub.ucc.co.ug/server/api/core/bitstreams/f4311a56-069c-4072-bf87-c679861da914/content
2. UCC, “New Communications Sector Report Highlights Efforts to Bridge Access and Usage Gaps,” 15 Dec 2025: https://www.ucc.co.ug/new-communications-sector-report-highlights-efforts-to-bridge-access-and-usage-gaps/
3. Uganda Ministry of Health, National Immunisation Strategy 2024–2028: https://library.health.go.ug/index.php/file-download/download/public/1724
4. Uganda MoH, National Health Products Traceability Strategy 2024/25–2028/29: https://library.health.go.ug/index.php/health-information-systems/digital-health/uganda-national-health-products-traceability-strategy
5. Uganda MoH, National Health Supply Chain Risk Register (2024): https://library.health.go.ug/medical-products-technologies/national-health-supply-chain-risk-register
6. UCC, Type Approval Application: https://www.ucc.co.ug/type-approval-application/
7. UCC, Framework for Radio Frequency Spectrum Sharing (adopted 30 Jun 2025): https://www.ucc.co.ug/wp-content/uploads/2025/12/Framework-For-Spectrum-Sharing_Adopted-20250630.pdf
8. Abdeljabar, Zennaro & Alouini, “Delay-Tolerant Networking to Extend Connectivity in Rural Areas Using Public Transport Systems: Design and Analysis,” IEEE Internet of Things Journal (2025): https://abdeljabar.net/files/publications/dtn-public-transport.pdf
9. “Rural Healthcare IoT Architecture Based on Low-Energy LoRa”: https://pmc.ncbi.nlm.nih.gov/articles/PMC8307208/
10. “Healthcare Supported by Data Mule Networks in Remote Communities of the Amazon Region”: https://onlinelibrary.wiley.com/doi/10.1155/2014/730760
11. “FloatingBlue: A Delay Tolerant Networks-Enabled Internet of Things Architecture for Remote Areas Combining Data Mules and Low Power Communications”: https://pmc.ncbi.nlm.nih.gov/articles/PMC11478402/

This is a practical research and execution brief, not a formal systematic review, regulatory opinion, clinical recommendation, security certification or proof of impact.
