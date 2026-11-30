# Uganda UCC radio-compliance note for Boda-Mesh

**Status:** desk-research note; not a regulatory approval, legal opinion, or permission to transmit.  
**Checked:** 30 November 2026. Re-check the current UCC publications before procurement or field work.

## Why this gate exists

Boda-Mesh is currently an application-layer software prototype. It does not transmit over LoRa. Any future radio implementation must be designed around Uganda's current spectrum conditions and equipment approval requirements, not around a module's advertised regional variant or range.

## UCC 863–870 MHz (868 MHz) technical requirements

UCC's *Technical Requirements for the Use of the 863–870 MHz (868 MHz) Band for Industrial, Scientific and Medical (ISM) in Uganda* (October 2019) states:

- The band is license-exempt only subject to the document's operational conditions, including a no-interference/no-protection basis.
- The document's general non-specific narrow/wideband and FHSS entries specify 25 mW ERP and a duty-cycle limit of 0.1% or listen-before-talk (LBT), with a stated 1% allowance in 865–868 MHz subject to the listed modulation/power conditions.
- The additional sub-band table lists different conditions: 868.0–868.6 MHz at 25 mW; 868.7–869.2 MHz at 25 mW; 869.4–869.65 MHz at 500 mW; and 869.7–870 MHz at 25 mW, with separate duty-cycle/LBT conditions and a special note for operation below 5 mW in 869.7–870 MHz.
- The document explicitly says the applicable duty cycles must be respected by gateways and end devices.
- Gateways or base stations deployed in the band must be registered with UCC.
- Equipment operated in the band is subject to UCC type approval.

These tables must not be reduced to a blanket statement that any 868 MHz LoRa radio may transmit at 500 mW. The permitted value depends on the exact sub-band, device/application category, emission characteristics and all applicable conditions. The exact proposed radio profile must be submitted to UCC for confirmation before procurement or transmission.

Official source: [UCC 863–870 MHz technical requirements (October 2019)](https://www.ucc.co.ug/download/technical-requirements-for-the-use-of-the-863-870mhz-868mhz-band-for-industrial-scientific-and-medical-ism-in-uganda/).

## Type approval and equipment checks

UCC's type-approval information describes approval as authorization for communications equipment to be sold, distributed, imported or used in Uganda. The published application process is through the [UCC eServices portal](https://eservices.ucc.co.ug/), where an applicant registers, submits the form and supporting documents, and receives an invoice if the application is satisfactory. The UCC framework says type approval is mandatory for applicable radio-frequency communications equipment, including equipment containing an RF device.

Official sources:
- [UCC Type Approval Application](https://www.ucc.co.ug/type-approval-application/)
- [UCC Framework on Type Approval of Communications Equipment](https://www.ucc.co.ug/download/the-framework-on-type-approval-of-communications-equipment-in-uganda/)
- [UCC eServices portal](https://eservices.ucc.co.ug/)

## Boda-Mesh compliance gate

Do not buy, import, install, connect or transmit with candidate LoRa equipment until the following have been documented:

1. Exact manufacturer, model, hardware revision and radio chipset/module.
2. Antenna type, gain, feed loss and resulting ERP/EIRP calculation.
3. Intended operating frequency/sub-band, channel plan, modulation, bandwidth and spreading factor.
4. Maximum conducted transmit power and configured ERP.
5. Airtime/duty-cycle calculation for the actual message schedule, including retries, acknowledgements and gateway traffic.
6. Whether LBT/AFA is required and how the implementation satisfies it.
7. UCC confirmation of the applicable equipment type-approval route and any gateway/base-station registration.
8. Written confirmation that the proposed use and equipment are suitable for the intended pilot.

Keep all early software and protocol demonstrations in simulation or non-radiating bench mode. A dummy load or conducted RF test setup should only be used by a suitably equipped person under an appropriately authorized test arrangement; do not radiate an unapproved configuration.

## Project boundary

This note does not establish that Boda-Mesh is approved, compliant, or ready for field use. It records a regulatory research gate. The project still needs a confirmed radio configuration, applicable UCC approvals/registration, embedded firmware, security review, controlled RF testing, and a supervised pilot with facility permission. It is not an emergency communications channel.

