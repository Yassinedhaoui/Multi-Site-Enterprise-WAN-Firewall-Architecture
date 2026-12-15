# Report Image Index

This index covers all **32 PNG assets** extracted or rendered from the supplied 49-page PFA report. Page numbers below are **1-based PDF pages**; the report’s printed chapter page numbers differ. The original PDF is not tracked.

- **9 embedded technical figures:** Figures 2.1–2.8 and 3.1. The two cover marks are excluded.
- **23 PDF-rendered crops:** tables, requirements and CLI output printed in the report. The LDP neighbors image joins two page crops with a white separator; no output was rewritten.
- The two external screenshots were sanitized before saving: the generic VRF screenshot has its external hostname and VRF identifier redacted; the generic pfSense dashboard has its hostname/login/LDAP host, device ID and example DNS/NTP/interface IPs redacted. No unsanitized copies are stored here.
- French labels and report values are preserved where shown. No firewall-policy GUI screenshot is present; the WAN fix is a report-text crop, not a simulated screenshot. The initial architecture proposal is stored in `configs/pfsense/` as a reference, not as evidence of deployed pfSense configuration.

## Topology

| Asset | Source | Caption / notes |
| --- | --- | --- |
| [topology-diagram.png](../../topology/topology-diagram.png) | Figure 3.1, PDF p. 36 | Implemented GNS3 topology: four sites, pfSense, CE routers and R1–R3. |
| [site-addressing.png](../../topology/site-addressing.png) | Table 2.8, PDF p. 33 | Site LAN, DMZ and transit networks. |
| [backbone-addressing.png](../../topology/backbone-addressing.png) | Table 2.9, PDF p. 33 | R1–R2, R1–R3 and R2–R3 networks. |
| [ospf-router-ids.png](../../topology/ospf-router-ids.png) | Table 2.10, PDF p. 33 | CE and PE Router-IDs; CE IDs are not documented as loopbacks. |
| [backbone-protocols-vrf.png](../../topology/backbone-protocols-vrf.png) | Tables 3.6–3.7, PDF p. 40 | Protocol layers, PE loopbacks and Route Distinguishers. |

## Verification

| Asset | Source | Caption / notes |
| --- | --- | --- |
| [ce-datacenter-cli.png](../../verification/ce-datacenter-cli.png) | §3.3.2, PDF p. 37 | CE-DCI interface status, OSPF neighbor and printed self-ping. |
| [ce-tunis-cli.png](../../verification/ce-tunis-cli.png) | §3.4.2, PDF p. 38 | CE-TUNIS interface status, OSPF neighbor and printed self-ping. |
| [ce-mahdia-cli.png](../../verification/ce-mahdia-cli.png) | §3.5.2, PDF p. 38 | CE-MAHDIA interface status, OSPF neighbor and printed self-ping. |
| [ce-djerba-cli.png](../../verification/ce-djerba-cli.png) | §3.6.2, PDF p. 39 | CE-DJERBA interface status, OSPF neighbor and printed self-ping. |
| [ospf-neighbors-r1.png](../../verification/ospf-neighbors-r1.png) | §3.8.1, PDF p. 40 | R1 core and CE-DCI OSPF neighbors. |
| [ospf-neighbors-r3.png](../../verification/ospf-neighbors-r3.png) | §3.8.3, PDF p. 42 | R3 core and Mahdia/Djerba CE neighbors. |
| [ldp-neighbors.png](../../verification/ldp-neighbors.png) | §3.8.1, PDF pp. 40–41 | R1 LDP peers R2 and R3; two page crops joined with a white separator. |
| [ldp-bindings.png](../../verification/ldp-bindings.png) | §3.8.1, PDF p. 41 | R1 loopback label bindings and `imp-null`. |
| [bgp-vpnv4.png](../../verification/bgp-vpnv4.png) | §3.8.2, PDF p. 41 | R1, R2 and R3 VPNv4 summaries and prefix counts. |
| [vrf-client-routing-table.png](../../verification/vrf-client-routing-table.png) | §3.8.3, PDF p. 42 | R3 `VRF CLIENT` routes for Datacenter/Tunis DMZs and Mahdia/Djerba LANs. |
| [ping-datacenter-to-tunis.png](../../verification/ping-datacenter-to-tunis.png) | §3.8.4, PDF p. 42 | VPCS Datacenter → Tunis ping; five replies. |
| [traceroute-datacenter-to-tunis.png](../../verification/traceroute-datacenter-to-tunis.png) | §3.8.4, PDF p. 42 | VPCS Datacenter → Tunis trace; seven hops. |
| [lan-isolation.png](../../verification/lan-isolation.png) | §3.8.5, PDF p. 43 | CE-DJERBA → Datacenter LAN gateway; `0/5`. |

## pfSense, security and supporting figures

| Asset | Source | Caption / notes |
| --- | --- | --- |
| [architecture-proposed.png](../../configs/pfsense/architecture-proposed.png) | Figure 2.8, PDF p. 32 | Initial architecture proposal retained as a pfSense reference; its firewall–CE `.1`/`.2` assignments differ from the implemented pfSense lab. |
| [pfsense-datacenter-interfaces.png](pfsense-datacenter-interfaces.png) | Table 3.2, PDF p. 37 | pfSense-DCI WAN, LAN and DMZ. |
| [pfsense-tunis-interfaces.png](pfsense-tunis-interfaces.png) | Table 3.3, PDF p. 37 | pfSense-TUNIS WAN, LAN and DMZ. |
| [pfsense-mahdia-interfaces.png](pfsense-mahdia-interfaces.png) | Table 3.4, PDF p. 38 | pfSense-MAHDIA WAN and LAN only. |
| [pfsense-djerba-interfaces.png](pfsense-djerba-interfaces.png) | Table 3.5, PDF p. 39 | pfSense-DJERBA WAN and LAN only. |
| [pfsense-wan-reserved-networks.png](pfsense-wan-reserved-networks.png) | §3.9.1, PDF p. 43 | Report text documenting the private/bogon blocking fix; not a GUI screenshot. |
| [firewall-security-requirements.png](firewall-security-requirements.png) | §2.2.1, PDF p. 19 | LAN/DMZ isolation, explicit filtering and source-preserving outbound NAT requirements; not applied-rule screenshots. |
| [pfsense-dashboard.png](pfsense-dashboard.png) | Figure 2.7, PDF p. 30 | Generic Wikimedia dashboard (2.7 branch); external identifiers and example IPs redacted. Not the lab configuration or proof of the exact deployed `2.7.2-RELEASE`. |
| [use-case-diagram.png](use-case-diagram.png) | Figure 2.1, PDF p. 20 | Administrator/end-user use cases; French labels retained. |
| [project-gantt.png](project-gantt.png) | Figure 2.2, PDF p. 22 | Theoretical schedule, not measured execution times. |
| [mpls-label-switching.png](mpls-label-switching.png) | Figure 2.3, PDF p. 23 | Generic Wikimedia MPLS label-switching illustration. |
| [vrf-global-vs-vrf.png](vrf-global-vs-vrf.png) | Figure 2.4, PDF p. 25 | Generic Wikimedia CLI illustration; external hostname and VRF identifier redacted. Not project `CLIENT` output. |
| [bgp-mpls-backbone.png](bgp-mpls-backbone.png) | Figure 2.5, PDF p. 26 | Generic Wikimedia PE/CE BGP/MPLS VPN illustration. |
| [ospf-multi-area.png](ospf-multi-area.png) | Figure 2.6, PDF p. 28 | Generic Wikimedia OSPF multi-area illustration; not the project topology. |

## Attribution and rights

The report captions credit **Wikimedia Commons** for Figures 2.3, 2.4, 2.5 and 2.7 under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), and Figure 2.6 under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The report does not supply original author names or file titles; none are inferred here. Figures 2.4 and 2.7 are modified only to redact external identifiers and example addresses. Retain this attribution and the applicable license when redistributing those images.

The cover marks and identity pages are not published. No repository-wide license is inferred for report-specific diagrams, tables or crops.

## Reproduce

From the repository root, with the supplied report available locally as `report.pdf` (ignored by Git):

```bash
python -m pip install -r scripts/requirements.txt
python scripts/extract-report-assets.py --pdf report.pdf
```
