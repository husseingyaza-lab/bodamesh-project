# Workshop software demo runbook

## Prepare
Use a laptop with Python 3.10 or newer. Extract the repository branch/archive. Use synthetic data only. No hardware or internet connection is required after Python is installed.

## Windows PowerShell

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -e .
python -m unittest discover -s tests -v
bodamesh-demo --db-dir .\\demo-data
bodamesh-dashboard --db .\\demo-data\\hospital.sqlite3
```

Open `http://127.0.0.1:8080` in a browser. Show the report record, status and message ID. The demo creates a synthetic stock report and stores it through the logical clinic → motorcycle → hospital path.

## Without package installation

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
Say: "This is a software simulation of the application workflow. It demonstrates message creation, persistence, duplicate handling and hospital-side storage. The radio link is not being transmitted in this demo; physical LoRa integration and field performance are the next validation stages."

## Recovery
Stop the server with Ctrl+C. The SQLite database remains on disk. Restart the dashboard with the same `--db` path to show persistence.
