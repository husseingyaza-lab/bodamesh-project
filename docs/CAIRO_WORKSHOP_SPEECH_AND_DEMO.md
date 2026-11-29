# Cairo Workshop: Three-Member Speech and Demo Guide
**Boda-Mesh | Brahman Innovation Workshop, Cairo | Working version 1.0**

## 2–3 minute team presentation
Target duration: approximately 2 minutes 40 seconds. Rehearse the handovers and keep the wording conversational.

### Member 1 — Problem and motivation (about 50 seconds)
“Imagine a health facility has an important stock update to send, but the connection is unreliable. The information is ready, the staff are ready, but the message has nowhere dependable to go.

This is not a claim that every rural facility in Uganda is disconnected. It is a practical question about what happens when connectivity is intermittent and operational information still needs to move.

Uganda’s Communications Commission reported that, as of July 2024, telecom networks covered 56.5 percent of the country’s land area and 76 percent of its population. Uganda’s Ministry of Health has also documented last-mile vaccine distribution and stock-visibility challenges in its National Immunisation Strategy.

We asked: can existing local mobility help carry selected logistics messages when a continuous network path is unavailable?”

### Member 2 — Solution and groundwork (about 55 seconds)
“Our proposal is Boda-Mesh. A clinic node creates and stores a small logistics message. When a participating motorcycle node comes within local radio range, it collects the message, stores it and carries it along its route. At the receiving facility, a gateway stores the message and the application acknowledges it.

The key idea is store, carry and forward—not instant internet access. Boda-Mesh is intended to complement existing health information and logistics systems, not replace them.

We have moved beyond a concept document. We built a Python application-layer prototype with a versioned message format, unique message IDs, expiry and hop limits, SQLite-backed storage, logical clinic, rider and hospital nodes, and a local dashboard/API foundation. We also have a synthetic end-to-end software demonstration.

To be precise, this is software groundwork. It is not yet a live LoRa radio network.”

### Member 3 — Demo, validation and ask (about 55 seconds)
“In the demonstration, we use synthetic stock data only. The clinic records 18 ORS packs, below an illustrative reorder threshold of 25, and requests 40. We disconnect the simulated internet path. The message remains queued, is collected by the rider node, carried to the receiving gateway, committed by the hospital-side application and acknowledged.

Our next work is to select compliant hardware, integrate firmware and radio transport, test power and reliability, and conduct a supervised pilot alongside existing reporting procedures.

We are looking for technical mentorship, health-logistics workflow partners, guidance on Uganda Communications Commission requirements, and support to acquire and test the hardware.

Boda-Mesh: store it, carry it, deliver it. Thank you.”

## Browser simulation runbook (2–3 minutes)
Open `demo/interactive-simulation.html` in a modern browser. It is a standalone local HTML file; no server or internet is required after the file is available.

1. State clearly: “This is a browser simulation of the application workflow, not a live radio demonstration.”
2. Select **Create synthetic report**. Show ORS 18 packs available, threshold 25, request 40.
3. Toggle **Internet available** off. Explain that this models loss of internet; local store-carry-forward remains available.
4. Click **Next step** through clinic queue, rider collection, carry, gateway persistence and destination application commit.
5. Emphasize that delivery is counted only after destination commit and acknowledgement.
6. Finish by naming the remaining physical proof points: hardware integration, UCC review, controlled route tests and supervised pilot.

## Judge questions — disciplined answers

**Is this actually LoRa?**  
“The current demonstration is the application-layer software workflow. It does not transmit over LoRa yet. Radio integration and embedded firmware are the next stage, after hardware and UCC requirements are confirmed.”

**What is novel?**  
“Store-carry-forward networking and data mules are established ideas. Our proposed contribution is to validate a narrow healthcare-logistics workflow around motorcycle mobility, durable message storage and destination-level acknowledgement in a Ugandan operating context. We still need workflow discovery and field evidence to establish the specific value.”

**Does it work without internet?**  
“The proposed local store-carry-forward path is designed not to depend on internet between nodes. The current browser demo simulates that logic; physical radio operation has not yet been proven.”

**Will it reduce stock-outs?**  
“That is not demonstrated. The immediate hypothesis is improved transport and visibility of selected logistics messages. Any stockout effect requires a properly designed pilot and independent measurement.”

**How do you protect patient information?**  
“The first pilot scope excludes patient-identifiable data. The current HMAC helper provides integrity/authentication only, not encryption. Production use would require reviewed authenticated encryption, device identity and key management, access control, replay protection and governance.”

**Is it approved by UCC?**  
“No approval is claimed. We will confirm the exact module, band, power, antenna and type-approval requirements with UCC before importing or operating equipment.”

**What does it cost?**  
“We do not yet have a validated bill of materials or total cost of ownership. We will include hardware, power, enclosures, installation, maintenance, training, rider coordination and compliance.”

**What if the rider never reaches the gateway?**  
“The message remains queued until a valid relay contact or expiry, subject to storage and retry limits. The system cannot promise delivery without a contact path; the pilot must measure route contact opportunities and define escalation procedures.”

## Presentation discipline and privacy
- Never describe the simulation as live radio transmission.
- Never claim measured range, delivery rate, power runtime, cost saving, stockout reduction or clinical outcome without evidence.
- Use synthetic data only; never show patient names, numbers, diagnoses or real facility stock data.
- Do not reveal keys, detailed radio settings, firmware parameters or unpublished IP.
- Do not call HMAC “encryption”.
- Do not claim UCC approval, health-system endorsement or pilot permission unless formally secured.
- Use accurate terms: “proposed”, “implemented in software”, “simulated”, “to be validated” and “planned pilot”.
- Rehearse speaker handovers; one member controls the laptop. Keep a backup screenshot/video in case the browser fails.

## Sources
- UCC Annual Communications Sector Report 2024: https://infohub.ucc.co.ug/server/api/core/bitstreams/f4311a56-069c-4072-bf87-c679861da914/content
- Uganda MoH National Immunisation Strategy 2024–2028: https://library.health.go.ug/index.php/file-download/download/public/1724
- Uganda MoH National Health Products Traceability Strategy 2024/25–2028/29: https://library.health.go.ug/index.php/health-information-systems/digital-health/uganda-national-health-products-traceability-strategy
- UCC Type Approval Application: https://www.ucc.co.ug/type-approval-application/
- IEEE IoT Journal 2025 DTN/public-transport data-mule study: https://abdeljabar.net/files/publications/dtn-public-transport.pdf
