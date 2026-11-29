# Workshop software demo runbook

## Option A — browser simulation (recommended for the Cairo workshop)
Open `demo/interactive-simulation.html` directly in a modern browser. It is a standalone local HTML file; no server or internet is required after the file is available locally.

1. State clearly: “This is a browser simulation of the application workflow, not a live radio demonstration.”
2. Select **Create synthetic report**. Show ORS 18 packs available, illustrative threshold 25, request 40.
3. Toggle **Internet available** off. Explain that this models loss of internet; local store-carry-forward remains available.
4. Click **Next step** through clinic queue, rider collection, carry, hospital gateway persistence and destination application commit.
5. Emphasize that delivery is counted only after destination commit and acknowledgement.
6. Finish with the remaining proof points: hardware integration, UCC review, controlled route tests and supervised pilot.

## Option B — Python dashboard
Use a laptop with Python 3.10 or newer. Extract the repository branch/archive. Use synthetic data only. No hardware is required.

### Windows PowerShell
```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -e .
python -m unittest discover -s tests -v
bodamesh-demo --db-dir .\\demo-data
bodamesh-dashboard --db .\\demo-data\\hospital.sqlite3
```

Open `http://127.0.0.1:8080`. Show the report record, status and message ID. The CLI demo creates synthetic ORS data: 18 packs, illustrative threshold 25 and request 40. This is a logical clinic → motorcycle → hospital software workflow.

### Without package installation
```bash
# macOS/Linux
PYTHONPATH=src python -m bodamesh.demo --db-dir ./demo-data
PYTHONPATH=src python -m bodamesh.dashboard --db ./demo-data/hospital.sqlite3

# Windows PowerShell
$env:PYTHONPATH = "src"
python -m bodamesh.demo --db-dir .\\demo-data
python -m bodamesh.dashboard --db .\\demo-data\\hospital.sqlite3
```

## Optional API inspection
- `GET /health` — local service health.
- `GET /api/records` — records and status counts.
- `POST /api/messages` — accepts a JSON message envelope and acknowledges only after the local SQLite write. Repeated IDs return a duplicate acknowledgement.

## Demonstration wording
Say: “This is a software simulation of the application workflow. It demonstrates message creation, persistence, duplicate handling and hospital-side storage. The radio link is not being transmitted in this demo; physical LoRa integration and field performance are the next validation stages.”

## Recovery
Stop the server with Ctrl+C. The SQLite database remains on disk. Restart the dashboard with the same `--db` path to show persistence.


## Dashboard network safety
The dashboard binds to 127.0.0.1 by default and has no authentication. Keep that default for the workshop. Do not expose it to a facility network or the public internet. The optional `--allow-remote` switch is for isolated trusted lab testing only and is not production-ready.
