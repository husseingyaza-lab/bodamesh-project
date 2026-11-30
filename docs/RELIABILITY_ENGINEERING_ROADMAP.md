# Boda-Mesh reliability engineering roadmap

**Document type:** design decisions and implementation backlog  
**Current maturity:** application-layer prototype; the items below are not claims that the browser demo or radio firmware implements these mechanisms.

## 1. Delivery contract

Boda-Mesh must distinguish three events:

1. **Link/frame receipt:** a radio adapter has decoded a frame. This alone is not delivery.
2. **Next-hop durable acceptance:** the receiving node validates the envelope and commits it to durable storage. Only then may it acknowledge the previous hop.
3. **Destination application commit:** the hospital-side application validates and commits the report transactionally. Only then is end-to-end application delivery counted.

Acknowledgements must identify the message and the hop/transaction they confirm. A late or unrelated acknowledgement must not delete another queued message.

## 2. Reliability mechanisms and acceptance rules

| Mechanism | Required behaviour | Acceptance evidence |
|---|---|---|
| Stable message identity | Globally unique message ID created at origin and unchanged across relays | Repeated delivery of same ID produces one application record |
| Idempotent receive | Persist a unique message-ID constraint and handle duplicates without repeating side effects | Duplicate injection returns duplicate/already-stored result; record count stays one |
| Durable queue | Persist before acknowledging; survive process restart/power-loss simulation | Restart after receive and before forwarding retains queued message |
| Hop limit | Increment hop count at each relay; reject forwarding when limit is exhausted | Boundary tests at max_hops and max_hops + 1 |
| Expiry / TTL | Reject expired message at every receive/forward boundary; retain expiry timestamp from origin | Fake-clock tests for just-before, exact-expiry and after-expiry |
| Retry policy | Bounded exponential backoff with jitter; cap attempts or retry horizon; do not create an unbounded busy loop | Deterministic injected clock/random source tests retry schedule and cap |
| ACK correlation | ACK contains message ID, sender/receiver identity and delivery stage | Wrong-ID, wrong-peer, stale and duplicate ACKs cannot clear queue |
| Priority | Urgent logistics reports may be prioritised, but starvation is bounded | Mixed-priority tests show priority and fairness behaviour |
| Storage limits | Bound queue size; reserve space for high-priority messages; expose rejected/full status | Capacity tests and explicit operator-visible failure |
| Security | Production payload confidentiality and authenticity require reviewed AEAD, per-device keys, rotation/revocation and replay protection | Threat model, key lifecycle review and independent implementation tests |

## 3. Recommended processing sequence

1. Decode and enforce maximum frame/payload size before allocating large buffers.
2. Parse the envelope and validate schema/protocol version, sender identity, message ID, expiry, priority and hop budget.
3. Authenticate and decrypt using a production-reviewed AEAD profile (not the prototype HMAC helper).
4. Begin a database transaction.
5. Insert using a unique message ID. If already present, return an idempotent duplicate result without re-running application side effects.
6. Commit the transaction.
7. Only after commit, issue the hop-level durable-acceptance ACK.
8. Schedule forwarding using the queue policy, link availability and bounded backoff.
9. At the hospital, commit the application record and outbox/ACK transaction atomically; return an application-level ACK only after commit.
10. Delete or mark the previous-hop queue item complete only when its matching ACK is validated.

## 4. Retry and forwarding policy

Use bounded exponential backoff with random jitter to avoid synchronised retries. A candidate software policy for simulation/testing is an initial 5-second delay, multiplier 2, 15-minute cap and 8 attempts, with expiry taking precedence. These are provisional test parameters, not approved LoRa airtime or regulatory settings. Radio retry timing must be redesigned after the exact hardware, modulation, airtime, duty-cycle and UCC conditions are confirmed.

Do not assume that every report needs a confirmed radio uplink. The application delivery contract can use selective acknowledgements for important reports while minimising unnecessary channel occupancy. Respect local regulatory limits and radio-module requirements.

## 5. Browser command-centre improvements, in order

1. Fix and regression-test the current global event-sequence behaviour for multiple concurrent messages.
2. Add per-message identity and lifecycle cards rather than showing only aggregate queue totals.
3. Add rider/hospital failure and recovery controls with clear pending/retry state.
4. Add a configurable TTL and hop-limit demonstration with explicit expired/blocked terminal states.
5. Add duplicate injection and show that a second copy does not create a second destination commit.
6. Add a retry timeline with bounded backoff and a labelled illustrative clock.
7. Add queue capacity and priority scenarios.
8. Add downloadable synthetic run report containing scenario inputs, assumptions, event trace and computed metrics.
9. Add a clear separation between logical application events and any future radio-layer metrics.

## 6. Non-negotiable maturity and safety boundaries

- Browser and Python simulations are not LoRa transmission or embedded firmware.
- Schematic nodes are not GPS locations or surveyed routes.
- Modelled delay is not measured latency; modelled delivery is not packet delivery ratio.
- No patient-identifiable data should be used in demonstrations or tests.
- The system is not a clinical decision system or emergency communication channel.
- Do not procure, import, configure or transmit radio equipment until the exact proposed equipment and operating parameters have been checked against current UCC requirements and approvals.
- Do not claim UCC approval, field readiness, cybersecurity certification, cost savings or health outcomes without corresponding independent evidence.

## 7. Technical references

- The Things Industries, [LoRaWAN device best practices](https://www.thethingsindustries.com/docs/hardware/devices/concepts/best-practices/): payload minimisation, avoiding excessive confirmed uplinks, backoff/jitter, power and regional duty-cycle considerations.
- LoRa Alliance, [LoRaWAN 1.1 Specification](https://lora-alliance.org/wp-content/uploads/2020/11/lorawantm_specification_-v1.1.pdf): protocol acknowledgement semantics; this is a reference for LoRaWAN behaviour, not a claim that Boda-Mesh currently implements LoRaWAN.
- Semtech LoRa Basics Modem, [Store and Forward](https://github.com/Lora-net/usp/tree/main/protocols/lbm_lib/smtc_modem_core/modem_services/store_and_forward): flash-backed queue and acknowledgement-driven release pattern.
- Uganda Communications Commission, [863–870 MHz technical requirements](https://www.ucc.co.ug/download/technical-requirements-for-the-use-of-the-863-870mhz-868mhz-band-for-industrial-scientific-and-medical-ism-in-uganda/): local spectrum conditions; the separate UCC compliance note remains the project-specific procurement/transmission gate.
