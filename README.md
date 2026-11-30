# Boda-Mesh software prototype

Offline, store-carry-forward logistics reporting for rural healthcare. This branch adds an application-level software prototype alongside the original proposal, preserved at `docs/ORIGINAL_PROPOSAL.md`.

> **Status boundary:** Python code simulates logical message transfer. It is not embedded firmware and does not transmit over LoRa. Physical radio performance, UCC compliance, production security and field outcomes remain to be tested.

## Quick start
Requires Python 3.10+. Runtime uses only the Python standard library.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -e .
python -m unittest discover -s tests -v
bodamesh-demo --db-dir ./demo-data
bodamesh-dashboard --db ./demo-data/hospital.sqlite3
```
Open http://127.0.0.1:8080. The dashboard includes `GET /health`, `GET /api/records`, and `POST /api/messages`; the ingest endpoint acknowledges only after the local SQLite write and returns a duplicate acknowledgement for repeated IDs. The dashboard has no authentication and binds to loopback by default; do not expose it to a facility LAN or the public internet. The optional `--allow-remote` flag is only for isolated trusted lab testing.

## Interactive simulations
- **[Boda-Mesh Network Command Centre](https://boda-mesh-command-centre.vercel.app/)** — hosted interactive topology, node selection, fault injection, queue/delivery metrics and event stream. The scenario delays are illustrative, and the map is schematic rather than GPS.
- `demo/index.html` — source for the hosted command centre; open locally in a modern browser if needed.
- `demo/interactive-simulation.html` — original standalone workshop simulation with step/auto-run controls, simulated internet outage, message lifecycle, synthetic ORS stock report and event log.

Both browser demonstrations use synthetic data only. They do not use live radio, GPS or real facility data. See `demo/README.md`.

## Repository map
- `src/bodamesh/` — protocol, SQLite queue, node roles, simulation and dashboard/API.
- `tests/` — automated tests.
- `demo/index.html` — hosted network command centre source.
- `demo/interactive-simulation.html` — original standalone browser simulation.
- `demo/README.md` — browser simulation instructions and limitations.
- `docs/ORIGINAL_PROPOSAL.md` — preserved original proposal.
- `docs/PROTOCOL.md`, `docs/ARCHITECTURE.md` — application protocol and architecture.
- `docs/COMMAND_CENTRE_VALIDATION_PLAN.md` — browser simulation acceptance scenarios and evidence rules.
- `docs/COMMAND_CENTRE_BROWSER_VALIDATION_2026-11-30.md` — live deployment browser test record, scenario outcomes and limitations.
- `docs/RELIABILITY_ENGINEERING_ROADMAP.md` — message delivery contract, idempotency, durable queues, TTL, retry/ACK policy and engineering backlog.
- `docs/SECURITY_PRIVACY.md` — security/privacy baseline.
- `docs/FIRMWARE_INTEGRATION.md` — embedded integration contract.
- `docs/HARDWARE_SELECTION.md` — provisional hardware categories and selection checks.
- `docs/UGANDA_UCC_RADIO_COMPLIANCE.md` — UCC 863–870 MHz operating conditions, type approval and procurement/transmission gates.
- `docs/PILOT_PLAN.md` — pilot stages and evidence plan.
- `docs/VALIDATION_CHECKLIST.md` — staged readiness gates, hardware/radio test checklist and pilot evaluation record.
- `docs/DEMO_RUNBOOK.md` — Python dashboard/CLI demo instructions.
- `docs/CAIRO_WORKSHOP_SPEECH_AND_DEMO.md` — three-member pitch, judge Q&A and presentation discipline.
- `docs/RESEARCH_AND_EXECUTION_BRIEF.md` — evidence, technical positioning, staged pilot and metrics.
- `docs/WORKSHOP_BRIEF.md` — presentation-ready progress summary.

Use synthetic data for demonstrations. Do not enter patient-identifiable information. HMAC does not encrypt data; production requires reviewed AEAD and per-device key management. Hardware frequency, power, duty cycle and equipment approval must be verified with UCC before deployment.
