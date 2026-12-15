# Multi-Site Enterprise WAN with MPLS L3VPN

## Project overview

This PFA (final-year) project for **Next Step** designs and simulates a secure WAN connecting a central Datacenter (HQ) with three Tunisian branch offices: **Tunis (BR1)**, **Mahdia (BR2)** and **Djerba (BR3)**. The GNS3 lab uses Cisco IOS provider-edge (PE) and customer-edge (CE) routers, an MPLS L3VPN backbone, and pfSense firewalls. The Datacenter hosts shared application resources; its DMZ is intended to be reachable from the branches while internal LANs remain isolated from other sites.

- Academic year: **2025–2026**; program: Network and Systems Engineering, ISSAT Gafsa.
- Author and supervisor names: `[REDACTED]`.
- Source: supplied PFA report, especially §§ 1.3–1.7, 2.6–2.8 and 3.1–3.9. The report is not included in this checkout.

## Network architecture and objectives

| Site | Role | Firewall | CE router | PE router |
| --- | --- | --- | --- | --- |
| Datacenter (HQ) | Shared application servers; LAN and DMZ | pfSense-DCI | CE-DCI | R1 |
| Tunis (BR1) | Commercial agency; LAN and a DMZ test PC | pfSense-TUNIS | CE-TUNIS | R2 |
| Mahdia (BR2) | Regional agency; LAN only | pfSense-MAHDIA | CE-MAHDIA | R3 |
| Djerba (BR3) | Regional agency; LAN only | pfSense-DJERBA | CE-DJERBA | R3 |

The backbone is a triangle: **R1 ↔ R2 ↔ R3 ↔ R1**. R1, R2 and R3 are PE routers; R3 serves both Mahdia and Djerba. No separate P router is named or deployed. The PE routers peer in a full mesh over loopbacks; the CE routers use ordinary OSPF to reach their attached PE. The report describes full-mesh site connectivity through a shared Route Target; firewall policy separately controls which traffic is exposed.

Technical objectives: interconnect all sites; provide access to shared Datacenter resources; isolate internal LANs from other sites; apply explicit filtering and NAT; use dynamic routing and a scalable VRF design; and validate each protocol layer before testing end-to-end traffic.

### Implemented GNS3 topology

![Implemented GNS3 topology showing four sites, pfSense firewalls, CE routers and the R1–R3 backbone](topology/topology-diagram.png)

*Report Figure 3.1 (PDF page 36): the implemented lab. R1 serves the Datacenter, R2 serves Tunis, and R3 serves both Mahdia and Djerba. The initial FortiGate design is shown separately in the gallery below.*

## Technologies and protocol roles

| Technology | Role in this project |
| --- | --- |
| GNS3 | Network simulation environment for Cisco IOS routers and pfSense virtual firewalls. |
| Cisco IOS | Backbone PE and site CE routers; the report identifies `advipservices` / `adventerprisek9` feature sets for MPLS/VRF support, not an exact IOS version. |
| MPLS L3VPN | Transports site traffic across the provider backbone using labels; isolates the customer routing context from the global routing table. |
| LDP | Distributes labels between core neighbors; the report records operational sessions and `imp-null` bindings. |
| OSPF | Global process `100`, area `0`, supplies backbone/loopback reachability. PE–CE routing uses process `1` in `VRF CLIENT`; routes are redistributed between OSPF and BGP in the VRF. The report does not state a separate PE–CE OSPF area. |
| VRF `CLIENT` | A single customer VRF instantiated on each PE; all four sites participate. PE–CE interfaces belong to it; core interfaces and PE loopbacks are global. |
| MP-iBGP / VPNv4 | Exchanges VPN routes between PE loopbacks in AS `65000`. Each PE peers with the other two. |
| pfSense `2.7.2-RELEASE` (`amd64`) | Per-site stateful firewall; WAN/LAN/DMZ segmentation, filtering and NAT. |
| FortiGate | Originally specified and retained as the production migration option; **not deployed or configured** in the GNS3 lab. |
| VPCS | Simulates the Datacenter DMZ server and Tunis DMZ test PC (`PC1`). |

## Logical segmentation and security

| PE | Loopback0 / BGP-LDP ID | Route Distinguisher | Route Target import | Route Target export |
| --- | --- | --- | --- | --- |
| R1 | `10.0.0.1/32` | `65000:1` | `65000:100` | `65000:100` |
| R2 | `10.0.0.2/32` | `65000:2` | `65000:100` | `65000:100` |
| R3 | `10.0.0.3/32` | `65000:3` | `65000:100` | `65000:100` |

The RD distinguishes VPNv4 prefixes on different PEs; the shared import/export RT enables exchange between the sites. The single VRF does **not** mean each site has its own VRF or that internal LANs are exposed. The report describes explicit firewall rules between LAN, DMZ and WAN, with internal LANs inaccessible from other sites and the Datacenter DMZ explicitly accessible from branches. The R3 routing table also shows Mahdia/Djerba LAN prefixes; route visibility is not proof of permitted access. The exact firewall rule syntax, service ports and NAT rule entries are not provided.

- pfSense: manual outbound NAT is described as the way to preserve real source addresses for inter-site traffic. Every pfSense WAN had **Block private networks** and **Block bogon networks** disabled because it faces a private backbone, not the Internet. Default routes on the firewalls were an objective; no exact routing configuration is shown. See [pfSense summary](configs/pfsense/README.md).
- FortiGate: planned, not deployed; no FortiGate rules, NAT, routing or VPN settings are documented as applied. See [FortiGate summary](configs/fortigate/README.md).
- IPsec inter-site encryption, CARP high availability, application filtering/IDS/IPS and Ansible automation are future improvements, not implemented features.

## Verification and testing

1. Check CE interfaces with `show ip interface brief`; `GigabitEthernet0/0` and `GigabitEthernet0/1` were `up/up` on all four CEs.
2. Check OSPF using `show ip ospf neighbor`; confirm PE neighbors and PE–CE adjacencies reach `FULL`.
3. Check `show mpls ldp neighbor` and `show mpls ldp bindings`; R1’s R2/R3 peers were `Oper`, and loopback bindings included `imp-null`.
4. Check `show bgp vpnv4 unicast all summary`; each PE received prefixes from both peers (R1: `2/4`, R2: `2/4`, R3: `2/2`).
5. Check `show ip route vrf CLIENT`; R3 showed Datacenter/Tunis DMZ routes via BGP and Mahdia/Djerba LAN routes via OSPF `E2`.
6. From the Datacenter VPCS server (`10.10.20.10`), the report shows `ping 10.20.20.10` and `trace 10.20.20.10` to Tunis PC1. Five ping replies were recorded; the trace reached the destination. The report’s summary also states Datacenter access from all branches, but no separate Mahdia/Djerba end-to-end host test is shown.
7. From `CE-DJERBA`, `ping 10.10.10.1` returned `0/5`, confirming the documented Datacenter LAN isolation test; it is not a blanket test of every LAN pair.

See [verification commands and observed results](verification/verification-commands.md) for command details and test limitations.

## Visual evidence

The report contains **11 embedded images**; only the **9 technical figures** are published (the two cover marks are excluded). The remaining PNGs are **direct PDF crops** of CLI output, tables and requirements, not recreated screenshots; project values were not changed. The two external Wikimedia screenshots were sanitized before publication. No actual pfSense firewall-policy GUI screenshot is present in the report: the WAN fix is shown as a report-text crop. See the [complete asset index and attribution](docs/assets/README.md) for sources, licenses and redactions.

<details>
<summary>Open the full image gallery (31 additional images)</summary>

### Topology and addressing

**Initial architecture (Figure 2.8):** FortiGate was planned, not deployed; the firewall–CE `.1`/`.2` assignments differ from the implemented pfSense lab.

![Initial proposed FortiGate architecture and addressing](topology/architecture-proposed.png)

**Site networks (Table 2.8):** LAN, DMZ and site transit networks from the report.

![Site LAN, DMZ and transit addressing table](topology/site-addressing.png)

**Backbone links (Table 2.9):** R1–R2, R1–R3 and R2–R3 transit networks.

![Backbone link addressing table](topology/backbone-addressing.png)

**OSPF Router-IDs (Table 2.10):** CE and PE identifiers; CE IDs are not documented as loopbacks.

![OSPF Router-ID table](topology/ospf-router-ids.png)

**Backbone layers and VRF identifiers (Tables 3.6–3.7):** OSPF/LDP/BGP layers, PE loopbacks and route distinguishers.

![Backbone protocol layers and VRF route distinguisher tables](topology/backbone-protocols-vrf.png)

### Verification and CLI evidence

**CE-DCI:** interface status, OSPF neighbor and the printed self-ping.

![CE-DCI interface, OSPF and ping output](verification/ce-datacenter-cli.png)

**CE-TUNIS:** interface status, OSPF neighbor and the printed self-ping.

![CE-TUNIS interface, OSPF and ping output](verification/ce-tunis-cli.png)

**CE-MAHDIA:** interface status, OSPF neighbor and the printed self-ping.

![CE-MAHDIA interface, OSPF and ping output](verification/ce-mahdia-cli.png)

**CE-DJERBA:** interface status, OSPF neighbor and the printed self-ping.

![CE-DJERBA interface, OSPF and ping output](verification/ce-djerba-cli.png)

**R1 OSPF:** core neighbors and CE-DCI adjacency.

![R1 OSPF neighbor output](verification/ospf-neighbors-r1.png)

**R3 OSPF:** core neighbors and the Mahdia/Djerba CE adjacencies.

![R3 OSPF neighbor output](verification/ospf-neighbors-r3.png)

**R1 LDP neighbors:** R2 and R3 sessions; the two report-page crops are joined at the page break.

![R1 LDP neighbors across report pages 40 and 41](verification/ldp-neighbors.png)

**R1 LDP bindings:** loopback labels and `imp-null` entries.

![R1 MPLS LDP label bindings](verification/ldp-bindings.png)

**MP-iBGP VPNv4:** R1, R2 and R3 summaries with received-prefix counts.

![BGP VPNv4 summaries for R1, R2 and R3](verification/bgp-vpnv4.png)

**R3 VRF routing:** Datacenter/Tunis DMZ routes via BGP and Mahdia/Djerba LAN routes via OSPF `E2`.

![R3 VRF CLIENT routing table](verification/vrf-client-routing-table.png)

**Datacenter → Tunis ping:** five replies from the Tunis DMZ test host.

![VPCS ping from Datacenter to Tunis](verification/ping-datacenter-to-tunis.png)

**Datacenter → Tunis traceroute:** the seven-hop path printed in the report.

![VPCS traceroute from Datacenter to Tunis](verification/traceroute-datacenter-to-tunis.png)

**LAN isolation:** CE-DJERBA to the Datacenter LAN gateway returned `0/5`.

![CE-DJERBA ping to the Datacenter LAN gateway](verification/lan-isolation.png)

### Firewall and security

**pfSense-DCI interfaces (Table 3.2):** WAN, LAN and DMZ assignments.

![pfSense Datacenter interface table](docs/assets/pfsense-datacenter-interfaces.png)

**pfSense-TUNIS interfaces (Table 3.3):** WAN, LAN and DMZ test-host assignments.

![pfSense Tunis interface table](docs/assets/pfsense-tunis-interfaces.png)

**pfSense-MAHDIA interfaces (Table 3.4):** WAN and LAN only; no DMZ was deployed.

![pfSense Mahdia interface table](docs/assets/pfsense-mahdia-interfaces.png)

**pfSense-DJERBA interfaces (Table 3.5):** WAN and LAN only; no DMZ was deployed.

![pfSense Djerba interface table](docs/assets/pfsense-djerba-interfaces.png)

**WAN reserved networks (section 3.9.1):** report text documenting the private/bogon blocking fix; not a GUI screenshot.

![Report excerpt describing pfSense WAN reserved-network settings](docs/assets/pfsense-wan-reserved-networks.png)

**Security requirements (section 2.2.1):** report text specifying LAN/DMZ isolation, explicit firewall rules and source-preserving outbound NAT; requirements are not proof of applied rules.

![Report excerpt describing LAN isolation, firewall filtering and outbound NAT requirements](docs/assets/firewall-security-requirements.png)

**Generic pfSense dashboard (Figure 2.7):** Wikimedia illustration of the 2.7 branch, not the lab configuration or proof of the exact deployed `2.7.2-RELEASE`; external identifiers and example IPs are redacted.

![Sanitized generic pfSense dashboard illustration](docs/assets/pfsense-dashboard.png)

### Supporting diagrams

**Use-case diagram (Figure 2.1):** administrator and end-user interactions; labels are in French as in the report.

![Use-case diagram for the MPLS L3VPN architecture](docs/assets/use-case-diagram.png)

**Theoretical Gantt chart (Figure 2.2):** planned phases, not measured execution times.

![Theoretical project Gantt chart](docs/assets/project-gantt.png)

**MPLS label switching (Figure 2.3):** generic Wikimedia illustration; not the GNS3 topology.

![Generic MPLS label-switching illustration](docs/assets/mpls-label-switching.png)

**Global versus VRF routing (Figure 2.4):** generic Wikimedia CLI illustration; external hostname and VRF identifier are redacted, not project `CLIENT` output.

![Sanitized generic global-versus-VRF routing illustration](docs/assets/vrf-global-vs-vrf.png)

**BGP/MPLS VPN backbone (Figure 2.5):** generic Wikimedia PE/CE illustration; not the lab topology.

![Generic BGP/MPLS VPN backbone illustration](docs/assets/bgp-mpls-backbone.png)

**OSPF multi-area example (Figure 2.6):** generic Wikimedia illustration; not the project’s OSPF configuration.

![Generic OSPF multi-area illustration](docs/assets/ospf-multi-area.png)

</details>

## Repository structure

```text
.
├── .gitignore                        # Heavy/temporary files and sensitive exports
├── README.md                         # Project overview and visual evidence
├── configs/
│   ├── fortigate/README.md           # Planned FortiGate status and scope
│   └── pfsense/README.md             # Implemented pfSense policy summary
├── docs/
│   └── assets/                       # 13 PNGs plus source/attribution index
│       └── README.md
├── gns3/
│   └── README.md                     # Instructions for an optional sanitized project
├── scripts/
│   ├── extract-report-assets.py      # Reproduce report images and crops
│   └── requirements.txt
├── topology/                         # 6 PNGs plus addressing plan
│   ├── addressing-plan.md
│   ├── topology-diagram.png          # Implemented GNS3 topology
│   └── architecture-proposed.png     # Initial FortiGate design
└── verification/                     # 13 PNGs plus commands and results
    ├── verification-commands.md
    ├── bgp-vpnv4.png
    ├── vrf-client-routing-table.png
    └── traceroute-datacenter-to-tunis.png
```

The [asset index](docs/assets/README.md) lists every PNG, its source page and its caption. The checkout contains documentation and report-derived images only; it does not include a runnable GNS3 project, IOS configuration files, firewall exports or raw packet captures.

## GNS3 project files

No runnable `.gns3` project or appliance images were supplied. See [GNS3 project instructions](gns3/README.md) for where to place a sanitized project and how to open it. The `.gitignore` excludes appliance images, portable archives, runtime files, packet captures and sensitive exports; small sanitized `.gns3` files are not ignored.

## Reproduce the report images

The original report is not tracked. To regenerate the PNGs from your local copy:

```bash
python -m pip install -r scripts/requirements.txt
python scripts/extract-report-assets.py --pdf report.pdf
```

`report.pdf` is ignored by Git. The script extracts embedded images with their transparency masks and renders CLI/table crops directly from the PDF. It sanitizes the two external screenshots before saving them; it does not write unsanitized copies.
