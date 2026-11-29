# Software architecture

Clinic node creates and persists stock reports → LoRa encounter → motorcycle node stores/carries/forwards → hospital LoRa gateway persists → local Wi-Fi/Ethernet → local ingest service → SQLite/local database → offline dashboard.

Clinic captures validated inventory data. Motorcycle nodes opportunistically exchange missing messages. Hospital gateway acknowledges radio receipt only after durable persistence. Ingest validates, deduplicates transactionally and acknowledges application storage after commit. Dashboard reads local data without internet.

Current Python code models node roles, SQLite queues, envelope validation, duplicate rejection, a deterministic clinic-to-boda-to-hospital simulation and a local dashboard. It does not drive LoRa hardware, implement over-air peer discovery or constitute embedded firmware. Keep radio driver separate from application protocol.
