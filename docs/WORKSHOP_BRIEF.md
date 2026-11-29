# Boda-Mesh — workshop progress brief

## One-sentence description
An offline, delay-tolerant logistics reporting network using LoRa-equipped motorcycle data mules to carry routine health-facility stock reports across intermittent-connectivity areas to a local hospital receiver and offline dashboard.

## Implemented in software prototype
- Versioned message envelope with unique IDs, timestamps, expiry, priority and hop limits.
- Stock-report validation and clinic message creation.
- SQLite durable queues for clinic, motorcycle and hospital logical nodes.
- Store-carry-forward workflow in a deterministic software simulation.
- Duplicate rejection through message-ID uniqueness.
- Hospital-side local HTTP ingestion endpoint: POST /api/messages validates and stores a report, then acknowledges after database commit; duplicates receive a distinct acknowledgement.
- Offline dashboard and JSON read API.
- HMAC-SHA256 integrity/authentication demonstration helper (not encryption).
- Automated tests for end-to-end logical delivery, duplicate rejection, expiry, hop limits, integrity, ingest acknowledgement and invalid stock quantities.

## What this proves
The application-level data lifecycle can be exercised without cellular data or an internet service. It provides a reproducible base for hardware integration.

## What it does not prove
No physical LoRa transmission, radio range, moving-motorcycle performance, multi-hop radio discovery, battery runtime, rider participation, regulatory approval, production-grade encryption or field reliability has yet been demonstrated.

## Next gates
Select compliant LoRa hardware; implement embedded firmware and radio adapters; add AEAD and key lifecycle; run bench/radio/route tests; conduct supervised pilot with facility and rider consent.

## Workshop ask
Seek technical mentorship, radio test equipment, healthcare workflow feedback, pilot-site introductions and support for compliant hardware procurement and supervised field evaluation.
