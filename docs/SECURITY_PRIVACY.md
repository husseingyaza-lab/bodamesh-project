# Security and privacy baseline

- Pilot payloads are logistics stock data only; prohibit patient-identifiable data.
- Unique device identities and credentials; never use one fleet-wide production secret.
- Authenticated encryption (AEAD) for production radio payloads. Demo HMAC is not encryption.
- Key provisioning, rotation, revocation and lost-device response.
- Authenticate gateway on local network; restrict dashboard to facility LAN; loopback bind by default.
- Role-based staff access and audit logs; riders do not view health-facility report contents.
- Optional GNSS requires opt-in consent, purpose limitation, access controls and retention limit.
- Expiry, timestamps, counters and idempotency keys reduce stale/replayed/duplicate processing.
- Secure database backups, restore tests, device inventory and update procedures.

This is a design baseline, not a security certification or legal compliance determination.
