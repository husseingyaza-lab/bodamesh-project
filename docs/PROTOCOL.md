# Boda-Mesh application protocol v1

Versioned JSON envelope: UUID message ID, protocol/schema versions, message type, origin/destination, creation/expiry timestamps, priority, hop count/limit and typed payload. Initial type is stock_report with facility ID and item code/quantity/unit entries. Do not include patient-identifiable data.

Delivery states are local to each node: queued → received → delivered; expired/rejected are error states. A sender's delivered state means the next node durably accepted the message, not that the hospital application received it. Hospital application delivery is confirmed only after database commit and application acknowledgement.

Receiver validates version, expiry and hop limit. Message ID is the idempotency key. Production senders retain copies until valid next-hop acknowledgement; retries need bounded backoff and jitter. Replication budgets and expiry bound circulation.

The included HMAC-SHA256 helper provides integrity/authentication only, not encryption. Production requires AEAD, unique per-device credentials, provisioning/rotation/revocation, replay protection and threat modelling. This is not an RFC 9171 Bundle Protocol implementation.

Radio adapter contract: send(frame), receive(timeout), link-quality metadata, airtime accounting and acknowledgement exchange. Fragmentation, payload size, duty-cycle and retry parameters depend on selected radio and applicable regulation.
