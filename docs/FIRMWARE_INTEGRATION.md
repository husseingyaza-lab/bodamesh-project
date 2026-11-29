# Embedded firmware integration contract

## Purpose
Define the software boundary between the tested application workflow and future microcontroller/radio firmware without prematurely locking the project to a particular module or regulatory configuration.

## Required embedded responsibilities
- Load a unique provisioned device identity and configuration.
- Maintain a durable outgoing/incoming message queue.
- Validate protocol version, expiry, message ID and hop budget.
- Exchange message inventory summaries and request missing message IDs when a contact is established.
- Transfer bounded frames, verify integrity/authentication, and acknowledge only after durable storage.
- Retry failed transfers with bounded backoff and jitter.
- Record contact time, peer ID, RSSI/SNR, airtime, retries and transfer outcome.
- Enforce priority and replication budgets; never allow optional GNSS messages to starve health logistics messages.
- Recover safely after power loss and low-voltage events.

## Radio driver interface
The selected radio adapter must expose send, receive, channel/configuration, link metrics and airtime accounting. The application layer must not depend directly on a particular LoRa chipset. Maximum payload, fragmentation, spreading factor, bandwidth, coding rate, transmit power and duty-cycle settings are deployment configuration, not hard-coded assumptions.

## Acknowledgement semantics
1. Radio-level packet reception is not a durable message acknowledgement.
2. The receiving node validates and persists the complete message.
3. Only then does it issue a signed/authenticated application acknowledgement containing message ID, receiver ID and accepted status.
4. Sender marks that hop complete only after validating the acknowledgement.
5. Hospital application acknowledgement is issued only after local database commit.

## Production security gate
Use a reviewed AEAD construction, per-device keys, authenticated device identity, replay protection, key rotation/revocation and secure provisioning. The Python HMAC helper is only a test aid and does not provide confidentiality.

## Acceptance tests before field use
Power interruption during write; duplicate packet; corrupted frame; expired message; wrong key; replayed acknowledgement; full storage; low battery; receiver application offline; long contact interruption; multiple messages of different priorities; and recovery after reboot.
