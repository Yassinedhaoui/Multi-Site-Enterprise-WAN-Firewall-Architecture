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

## Repository structure

```text
.
├── README.md                         # Project overview and architecture
├── topology/
│   └── addressing-plan.md            # Implemented addressing and design discrepancy
├── configs/
│   ├── pfsense/
│   │   └── README.md                 # Implemented pfSense policy summary
│   └── fortigate/
│       └── README.md                 # Planned FortiGate status and scope
└── verification/
    └── verification-commands.md      # Commands, observed output and limitations
```

Only documentation is supplied in this checkout; it does not include a GNS3 project, IOS configuration files, firewall exports or raw packet captures.
