# Boda-Mesh — workshop progress brief

## One-sentence description
A proposed offline, delay-tolerant logistics messaging pathway in which local clinic nodes store selected stock reports, motorcycle data-mule nodes carry them between contacts, and a receiving hospital gateway commits them to a local dashboard.

## Implemented in software prototype
- Versioned message envelope with unique IDs, timestamps, expiry, priority and hop limits.
- Stock-report validation and clinic message creation.
- SQLite durable queues for clinic, motorcycle and hospital logical nodes.
- Store-carry-forward workflow in a deterministic software simulation.
- Duplicate handling and durable next-hop acknowledgement logic.
- Hospital-side local HTTP ingestion endpoint: POST /api/messages validates and stores a report, then acknowledges after database commit; duplicates receive a distinct acknowledgement.
- Offline dashboard and JSON read API.
- HMAC-SHA256 integrity/authentication demonstration helper (not encryption).
- Automated tests covering end-to-end logical delivery, duplicate rejection/acknowledgement, expiry, hop limits, integrity, ingest acknowledgement and invalid stock quantities.
- Standalone interactive browser simulation at `demo/interactive-simulation.html`.
- Three-member Cairo workshop speech and judge demo guide at `docs/CAIRO_WORKSHOP_SPEECH_AND_DEMO.md`.
- Research and pilot execution brief at `docs/RESEARCH_AND_EXECUTION_BRIEF.md`.

## What this proves
The application-layer message lifecycle can be exercised in software without relying on a cellular data or internet service. It provides a reproducible foundation for embedded firmware and radio integration.

## What it does not prove
No physical LoRa transmission, radio range, moving-motorcycle performance, radio discovery, battery runtime, rider participation, regulatory approval, production-grade encryption, field reliability or supply-chain impact has yet been demonstrated.

## Next gates
Validate a narrow workflow with health-facility stakeholders; confirm candidate equipment and operating conditions with UCC; implement embedded firmware and radio adapters; add reviewed authenticated encryption and key lifecycle; run bench/radio/route tests; conduct a supervised pilot alongside existing processes.

## Workshop ask
Seek technical mentorship, radio test equipment, healthcare workflow feedback, pilot-site introductions and support for compliant hardware procurement and supervised field evaluation.

## Evidence and presentation discipline
The UCC coverage figure (56.5% land-area coverage and 76% population coverage) is from the Annual Communications Sector Report 2024 and is dated to July 2024. Ministry of Health last-mile distribution and stock-visibility findings cited in the research brief are specifically from the National Immunisation Strategy 2024–2028. Do not generalize these findings to every facility or commodity. The ORS stock figures in the workshop simulation are synthetic. Do not claim measured performance, cost savings, stockout reduction, UCC approval or production readiness.
