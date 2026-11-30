# Boda-Mesh Network Command Centre — Validation Plan

**Status:** acceptance plan for the browser-based command-centre prototype  
**Data class:** synthetic demonstration data only  
**Scope:** browser application logic and user-visible scenario behaviour. This is not radio, firmware, GPS, facility, or clinical validation.

## Verified implementation scope from source review

The hosted page is `demo/index.html`. Its current controls are: create logistics report, step through next event, run/pause sequence, reset run, Internet upstream toggle, three contact profiles, select four topology nodes, disable/enable rider, disable/enable hospital, restore nodes, and clear queues/metrics.

The implemented message path is:
1. Report created and placed in clinic queue.
2. Report copied to rider store; clinic retains its record.
3. Rider carries report; an illustrative delay is accumulated.
4. Hospital gateway receives and stores report.
5. Destination application commits report and the UI counts an ACK.

The UI uses synthetic messages and a schematic topology. The Internet toggle affects the optional upstream-sync node display; it does not block the local store-carry-forward path.

## Acceptance scenarios

| ID | Scenario | Reproducible action | Expected visible result |
|---|---|---|---|
| BM-S01 | Baseline | Reset; create one report; step through all five events | One generated, one destination commit, zero pending, 100% delivery ratio. |
| BM-S02 | Internet upstream outage | Reset; switch Internet upstream off; create and complete a report | Cloud/upstream node displays offline; local clinic → rider → hospital path still commits the report. |
| BM-S03 | Rider unavailable at creation | Reset; disable rider; create a report; step once | Report remains in clinic queue; warning says rider unavailable; no commit is counted. |
| BM-S04 | Rider recovery | Continue BM-S03; enable rider; step through retry and remaining events | Report proceeds from clinic queue to rider store, then hospital commit; delivery ratio reaches 100%. |
| BM-S05 | Hospital unavailable | Reset; create report; step until rider has carried it; disable hospital; step | Report remains in rider store; no destination commit or delivery ACK is counted. |
| BM-S06 | Hospital recovery | Continue BM-S05; enable hospital; step through receive and commit | Gateway stores report, destination commits it, and delivery ratio reaches 100%. |
| BM-S07 | Weak contact profile | Reset; choose Weak connectivity; create and complete report | Completed report contributes 24 illustrative minutes to the average modelled delay. |
| BM-S08 | Intermittent contact profile | Reset; choose Intermittent contact; create and complete report | Completed report contributes 41 illustrative minutes to the average modelled delay. |
| BM-S09 | Reset | Create/partially process reports; reset | Messages, sequence, cursor, delay totals, counters and node fault states return to initial values. |
| BM-S10 | Multiple reports | Create at least three reports before stepping through the sequence | Each report remains separately represented in the queue/event sequence; each commit increments the committed count once. |

## Metrics and interpretation

- **Reports generated:** number of synthetic report objects created.
- **Destination commits:** messages whose destination application commit event has been processed.
- **Messages pending:** generated messages not yet committed.
- **Delivery ratio:** destination commits divided by generated messages.
- **Modelled delay:** average of the selected illustrative profile constants for committed messages: Typical 12 min, Weak 24 min, Intermittent 41 min.

These delay values are hard-coded scenario assumptions for visual comparison. They are not measured latency, radio estimates, or predictions from field data. The current UI does not calculate packet delivery ratio, airtime, RSSI/SNR, energy use, or GPS route distance.

## Source-review findings and known limitations

- The browser simulation is an in-memory demonstration; refreshing the page resets its state.
- The node map is schematic, not GPS or a real route.
- The Internet toggle is an upstream status indicator; it is intentionally independent of the local relay path.
- Fault controls exist for rider and hospital. The current source does not model battery depletion or a separate clinic-node failure.
- Message IDs are generated for display; this page does not persist messages to a database or execute the Python protocol's durable queue.
- The UI does not implement cryptographic verification, AEAD, key management, radio framing, fragmentation, TTL expiry, priority scheduling, or RF airtime.
- The auto-run sequence uses a global event queue. Scenario testing should include multiple messages and fault recovery to detect ordering issues.
- The application-level Python prototype and the browser command-centre are separate demonstrations; passing one does not prove the other.

## Evidence record template

For each run, record:
- Scenario ID and test date/time
- Browser and version; device/viewport
- Exact actions and event order
- Expected result and observed result
- Console errors and failed network requests
- Screenshot or screen recording, if available

Use precise maturity labels: **implemented**, **simulated**, **automated-test passed**, **bench-tested**, **field-validated**. Never promote a result to a later category without the corresponding evidence.

## Release boundary

Passing these browser scenarios cannot establish radio performance, UCC approval, cybersecurity assurance, patient-data safety, operational suitability, cost savings, or health outcomes. The project is not an emergency communications channel. Any RF procurement or transmission remains gated on confirmation of the exact equipment/configuration and applicable UCC requirements.
