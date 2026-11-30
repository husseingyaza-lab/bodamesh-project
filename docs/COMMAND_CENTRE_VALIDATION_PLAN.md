# Boda-Mesh Network Command Centre — Validation Plan

**Status:** test plan for the browser-based application-layer simulator  
**Data class:** synthetic demonstration data only  
**Scope:** verify the current demonstration logic; this is not radio, firmware, GPS, facility, or clinical validation.

## What the simulator currently represents

The browser demo models a logistics report moving through these application states:

1. Created and retained in the clinic queue.
2. Copied to the motorcycle relay's store.
3. Carried toward the hospital.
4. Received and stored by the hospital gateway.
5. Committed by the destination application, after which an application acknowledgement is recorded.

The clinic retains its original record after handoff. Internet upstream availability is modelled separately from the local store-carry-forward path.

## Reproducible acceptance scenarios

| ID | Scenario | Action | Expected behaviour |
|---|---|---|---|
| BM-S01 | Baseline delivery | Create one report and advance through all events | Exactly one report is generated and eventually counted as committed; delivery ratio becomes 100%. |
| BM-S02 | Upstream outage | Turn off Internet upstream, then deliver a report | Local clinic → rider → hospital path remains usable; upstream state is shown as unavailable. |
| BM-S03 | Rider unavailable before handoff | Disable rider, create a report, advance events | Report remains pending at the clinic; it is not counted as delivered. |
| BM-S04 | Rider recovery | Re-enable rider and continue the pending sequence | The retained report can proceed to the next stage and be committed. |
| BM-S05 | Hospital unavailable | Disable hospital, advance a report to the destination stage | Report remains pending with the relay; no destination commit or delivery acknowledgement is counted. |
| BM-S06 | Hospital recovery | Re-enable hospital and continue | Pending report can reach destination commit; only then does the delivered count increase. |
| BM-S07 | Weak contact profile | Select weak connectivity and complete a report | The displayed modelled delay increases relative to the typical-contact assumption. |
| BM-S08 | Intermittent contact profile | Select intermittent contact and complete a report | The displayed modelled delay reflects the selected illustrative assumption. |
| BM-S09 | Reset | Create reports, then reset | Messages, queues, delay samples and counters return to their initial state. |
| BM-S10 | Multiple reports | Create several reports before completing the sequence | Each report remains individually traceable in the event stream and no report is silently counted as committed. |

## Metrics and interpretation

- **Generated:** number of synthetic reports created in the browser.
- **Destination commits:** reports whose destination application commit event has been modelled.
- **Pending:** reports not yet committed.
- **Delivery ratio:** committed reports divided by generated reports.
- **Modelled delay:** average of the scenario delay constants applied by the selected contact profile.

The current delay profile constants are illustrative UI assumptions (typical: 12 minutes, weak: 24 minutes, intermittent: 41 minutes). They are not measured network latency, nor estimates derived from a field trial.

## Known limitations to address in later engineering iterations

- No LoRa PHY/MAC implementation, radio airtime calculation, RSSI/SNR, or measured packet delivery ratio.
- No actual GPS coordinates or route geometry; the map is schematic.
- No durable browser reload persistence; the demo state is in-memory.
- No cryptographic protocol execution in this UI; security properties are documented separately.
- The current demo does not yet model message expiry/TTL, priority scheduling, duplicate suppression, per-hop acknowledgement timeouts, battery consumption, or measured contact windows.
- The current UI is a teaching and presentation model, not a clinical workflow or emergency communications service.

## Release gate

Before describing a scenario as tested, record the browser/device, date, scenario ID, actions performed, expected result, observed result, and any console/network errors. Keep separate labels for **implemented**, **simulated**, **automated-test passed**, **bench-tested**, and **field-validated**.

No field, radio-performance, regulatory-approval, patient-data, or health-outcome claim may be inferred from passing these browser scenarios.
