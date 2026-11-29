# Security and privacy baseline

- Pilot payloads are logistics stock data only; prohibit patient-identifiable data.
- Unique device identities and credentials; never use one fleet-wide production secret.
- Authenticated encryption (AEAD) for production radio payloads. Demo HMAC is not encryption and is not a production key-management solution.
- Key provisioning, rotation, revocation and lost-device response.
- The prototype dashboard API has no authentication. It binds to loopback by default; do not expose it to a facility LAN or the public internet for real use. The `--allow-remote` flag exists only for an isolated trusted test network and prints a warning.
- A production gateway must authenticate devices and dashboard users, restrict access by role, and maintain audit logs. Riders must not view health-facility report contents.
- Optional GNSS requires opt-in consent, purpose limitation, access controls and retention limit.
- Expiry, timestamps, counters and idempotency keys reduce stale/replayed/duplicate processing.
- Secure database backups, restore tests, device inventory and update procedures.
- Dashboard output renders incoming facility labels as text rather than HTML to reduce script-injection risk.

This is a design baseline, not a security certification or legal compliance determination.
