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
Open http://127.0.0.1:8080. For smoke testing without installing, use `PYTHONPATH=src python -m bodamesh.demo --db-dir ./demo-data` and `PYTHONPATH=src python -m bodamesh.dashboard --db ./demo-data/hospital.sqlite3`.

## Repository map
- `src/bodamesh/protocol.py` — envelope, validation and HMAC demonstration helper.
- `src/bodamesh/store.py` — durable SQLite queues.
- `src/bodamesh/nodes.py` — clinic, motorcycle and hospital roles.
- `src/bodamesh/demo.py` — software simulation.
- `src/bodamesh/dashboard.py` — offline dashboard and JSON API.
- `tests/` — automated tests.
- `docs/` — architecture, protocol, security, pilot plan and workshop brief.
- `docs/ORIGINAL_PROPOSAL.md` — preserved original proposal.

Use synthetic data for demonstrations. Do not enter patient-identifiable information. HMAC does not encrypt data; production requires reviewed AEAD and per-device key management.
