# Network Command Centre browser validation record

**Date:** 2026-11-30  
**Target:** https://boda-mesh-command-centre.vercel.app/  
**Source:** `demo/index.html`  
**Environment:** Windows desktop, Google Chrome via Playwright Core 1.62.1  
**Data:** Synthetic only

## Results

The deployed page returned HTTP 200 and the primary controls rendered. The following browser scenarios were exercised against the live deployment:

| Scenario | Observed result | Status |
|---|---|---|
| Baseline report creation and message lifecycle | Report progressed through clinic queue, rider store, transit, hospital persistence and destination commit | PASS |
| Internet upstream disabled | Local route still delivered the report; 1/1 delivered | PASS |
| Rider relay unavailable | Report remained pending; after relay recovery, 1/1 delivered | PASS |
| Hospital gateway unavailable | Report remained pending; after gateway recovery, 1/1 delivered | PASS |
| Typical contact profile | Displayed illustrative delay of 12.0 min; 1/1 delivered | PASS |
| Weak contact profile | Displayed illustrative delay of 24.0 min; 1/1 delivered | PASS |
| Intermittent contact profile | Displayed illustrative delay of 41.0 min; 1/1 delivered | PASS |
| Multiple reports | Two reports created and both delivered; 2/2 | PASS |
| Reset control | Metrics returned to zero after reset | PASS |
| Responsive layout | No horizontal overflow at viewport widths 390, 768 and 1440 CSS pixels | PASS |
| Browser runtime | No JavaScript page errors; no failed HTTP resources in the full subsequent runs | PASS |

An initial short smoke run surfaced one 404 resource response. It did not reproduce in the later full validation runs after the page reached network idle. This record does not identify the original resource, so it should not be treated as proof that every asset path has been exhaustively checked.

## Interpretation and limits

These results verify the current browser simulation's user-visible state transitions and controls in the tested browser. They do **not** establish:

- LoRa or LoRaWAN radio transmission, range, packet delivery ratio, RF interference tolerance or airtime compliance;
- real travel times, contact windows, GPS positions or facility routes;
- production queue durability, multi-device concurrency, security or cryptographic key management in the browser demo;
- deployment suitability for clinical workflows, patient data or emergency communications;
- field reliability, battery performance or health outcomes.

The 12, 24 and 41 minute values are illustrative scenario assumptions, not measurements. The schematic map is not geographic data. The browser demo remains separate from the Python/SQLite application-layer prototype.

## Reproduction outline

1. Open the hosted target URL in Chrome.
2. Create a logistics report and advance the event sequence until destination commit.
3. Disable internet upstream and repeat; confirm local delivery.
4. Disable the rider or hospital node, create a report, confirm it remains pending, restore the node and advance to commit.
5. Select each contact profile and confirm the displayed illustrative delay.
6. Create two reports and advance both to delivery.
7. Reset and inspect responsive layout at 390, 768 and 1440 CSS-pixel widths.

**Release boundary:** Browser validation only. Continue to label the product as a synthetic software simulation until radio, hardware, security and supervised field validation are separately completed.
