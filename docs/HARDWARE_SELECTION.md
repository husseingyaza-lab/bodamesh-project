# Hardware selection and provisional bill of materials

This is a requirements-based shopping checklist, not a final approved parts list. Do not purchase radios until the exact frequency, transmit power, antenna, duty-cycle limits and equipment approval requirements have been checked with the Uganda Communications Commission (UCC) and the intended pilot site.

| Node | Required categories | Selection checks |
|---|---|---|
| Clinic | Microcontroller, LoRa transceiver, antenna, non-volatile storage, simple staff input, regulated power supply | Local report entry, durable queue, serviceability, supported radio configuration |
| Motorcycle | Microcontroller, LoRa transceiver, antenna, persistent storage, fused DC input, protected DC/DC converter, backup battery/charger, enclosure and mounting | Vehicle voltage transients, low-voltage cutoff, vibration, heat, water/dust, safe wiring and antenna placement |
| Hospital gateway | LoRa transceiver, antenna, MCU or single-board computer bridge, local Wi-Fi/Ethernet, persistent storage | Store before acknowledging, local-network operation, recovery after PC/network outage |
| Bench/test | USB-UART adapters, bench supply, multimeter, spare antennas/coax, cables, test fixtures | Repeatable tests and safe power measurement |
| Optional | GNSS module | Include only after rider value, opt-in consent, privacy controls and power budget are agreed |

## Procurement decision gates
1. Confirm the pilot geography, expected route geometry, obstructions and endpoint placement.
2. Confirm UCC requirements for band, channel, output power, antenna gain, duty cycle and equipment conformity/type approval.
3. Compare modules on documentation, supply availability, library support, payload size, receive current, transmit current, sleep current and antenna options.
4. Select MCU based on memory, storage, power management, secure boot/update support and maintainability.
5. Measure current draw with the real firmware workload before sizing the backup battery. The 15-hour backup is a target, not a result.
6. Verify enclosure, mounting, wiring protection and maintenance access before installing on a motorcycle.

## Do not assume
- A LoRa module's advertised range is a field guarantee.
- A module's frequency label makes it automatically legal in Uganda.
- A power bank is a safe motorcycle power design.
- GPS is required for the core stock-reporting use case.
- One radio configuration works equally well at every pilot site.
