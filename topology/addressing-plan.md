# Addressing Plan

This plan records the **implemented GNS3 lab** from report Tables 2.8–2.10, 3.2–3.5 and 3.7, Figures 2.8 and 3.1, and §3.8. Masks are shown in the report’s CIDR notation (`/24`, `/30`, `/32`). `Not documented` means no value is shown; it is not an address placeholder. `Global` means outside VRF `CLIENT`. No named VRF is documented on CE routers, pfSense or hosts. No separate P router is named; R1, R2 and R3 are PEs.

## Visual references

| Image | Caption |
| --- | --- |
| [Implemented GNS3 topology](topology-diagram.png) | Figure 3.1: R1/R2/R3, CE routers, pfSense and site endpoints. |
| [Initial proposed architecture](architecture-proposed.png) | Figure 2.8: FortiGate design only; firewall–CE `.1`/`.2` assignments differ from the lab. |
| [Site addressing](site-addressing.png) | Table 2.8: LAN, DMZ and site transit networks. |
| [Backbone addressing](backbone-addressing.png) | Table 2.9: R1–R2, R1–R3 and R2–R3 networks. |
| [OSPF Router-IDs](ospf-router-ids.png) | Table 2.10: CE and PE identifiers. |
| [Backbone layers and VRF identifiers](backbone-protocols-vrf.png) | Tables 3.6–3.7: protocol layers, loopbacks and Route Distinguishers. |

## Site networks

| Site | Internal LAN | DMZ | pfSense ↔ CE transit | CE ↔ PE transit |
| --- | --- | --- | --- | --- |
| Datacenter (HQ) | `10.10.10.0/24` | `10.10.20.0/24` | `172.16.1.0/30` | `172.20.1.0/30` |
| Tunis (BR1) | `10.20.10.0/24` | `10.20.20.0/24` | `172.16.2.0/30` | `172.20.2.0/30` |
| Mahdia (BR2) | `10.30.10.0/24` | Not deployed | `172.16.3.0/30` | `172.20.3.0/30` |
| Djerba (BR3) | `10.40.10.0/24` | Not deployed | `172.16.4.0/30` | `172.20.4.0/30` |

## Site interfaces and endpoints

Interface names `Gi0/x` are abbreviations of `GigabitEthernet0/x`. The cloud `eth1` and VPCS `e0` labels are visible in Figure 3.1. Host masks come from their documented DMZ networks. CE interface masks come from the transit network plan.

| Site | Device | Interface / role | IP address | Mask | Connected to | VRF |
| --- | --- | --- | --- | --- | --- | --- |
| Datacenter | pfSense-DCI | `em0` / WAN | `172.16.1.1` | `/30` | CE-DCI `Gi0/0` | Not documented |
| Datacenter | pfSense-DCI | `em1` / LAN | `10.10.10.1` | `/24` | Cloud1 `eth1` | Not documented |
| Datacenter | pfSense-DCI | `em2` / OPT1-DMZ | `10.10.20.1` | `/24` | Serveur (VPCS) `e0` | Not documented |
| Datacenter | Serveur (VPCS) | `e0` / DMZ | `10.10.20.10` | `/24` | pfSense-DCI `em2` | Not documented |
| Datacenter | CE-DCI | `Gi0/0` | `172.16.1.2` | `/30` | pfSense-DCI `em0` | Not documented |
| Datacenter | CE-DCI | `Gi0/1` | `172.20.1.1` | `/30` | R1 `Gi0/2` | Not documented |
| Datacenter | R1 (PE) | `Gi0/2` | `172.20.1.2` | `/30` | CE-DCI `Gi0/1` | `CLIENT` |
| Tunis | pfSense-TUNIS | `em0` / WAN | `172.16.2.1` | `/30` | CE-TUNIS `Gi0/0` | Not documented |
| Tunis | pfSense-TUNIS | `em1` / LAN | `10.20.10.1` | `/24` | Cloud2 `eth1` | Not documented |
| Tunis | pfSense-TUNIS | `em2` / OPT1-DMZ | `10.20.20.1` | `/24` | PC1 (VPCS) `e0` | Not documented |
| Tunis | PC1 (VPCS) | `e0` / DMZ | `10.20.20.10` | `/24` | pfSense-TUNIS `em2` | Not documented |
| Tunis | CE-TUNIS | `Gi0/0` | `172.16.2.2` | `/30` | pfSense-TUNIS `em0` | Not documented |
| Tunis | CE-TUNIS | `Gi0/1` | `172.20.2.1` | `/30` | R2 `Gi0/2` | Not documented |
| Tunis | R2 (PE) | `Gi0/2` | `172.20.2.2` | `/30` | CE-TUNIS `Gi0/1` | `CLIENT` |
| Mahdia | pfSense-MAHDIA | `em0` / WAN | `172.16.3.1` | `/30` | CE-MAHDIA `Gi0/0` | Not documented |
| Mahdia | pfSense-MAHDIA | `em1` / LAN | `10.30.10.1` | `/24` | Cloud3 `eth1` | Not documented |
| Mahdia | CE-MAHDIA | `Gi0/0` | `172.16.3.2` | `/30` | pfSense-MAHDIA `em0` | Not documented |
| Mahdia | CE-MAHDIA | `Gi0/1` | `172.20.3.1` | `/30` | R3 `Gi0/2` | Not documented |
| Mahdia | R3 (PE) | `Gi0/2` | `172.20.3.2` | `/30` | CE-MAHDIA `Gi0/1` | `CLIENT` |
| Djerba | pfSense-DJERBA | `em0` / WAN | `172.16.4.1` | `/30` | CE-DJERBA `Gi0/0` | Not documented |
| Djerba | pfSense-DJERBA | `em1` / LAN | `10.40.10.1` | `/24` | Cloud4 `eth1` | Not documented |
| Djerba | CE-DJERBA | `Gi0/0` | `172.16.4.2` | `/30` | pfSense-DJERBA `em0` | Not documented |
| Djerba | CE-DJERBA | `Gi0/1` | `172.20.4.1` | `/30` | R3 `Gi0/3` | Not documented |
| Djerba | R3 (PE) | `Gi0/3` | `172.20.4.2` | `/30` | CE-DJERBA `Gi0/1` | `CLIENT` |

On **each CE**, `Gi0/2` and `Gi0/3` were shown as unassigned and `administratively down/down`. No DMZ interface is documented on pfSense-MAHDIA or pfSense-DJERBA. No cloud host IPs are documented.

## Backbone links

Endpoint assignments are shown in Figure 2.8 and corroborated by OSPF/LDP neighbor and binding output in §3.8. All backbone links are global, not in `CLIENT`.

| Network | Device / interface | IP address | Mask | Peer device / interface | Peer IP | VRF |
| --- | --- | --- | --- | --- | --- | --- |
| `172.31.12.0/30` | R1 `Gi0/1` | `172.31.12.1` | `/30` | R2 `Gi0/1` | `172.31.12.2` | Global |
| `172.31.12.0/30` | R2 `Gi0/1` | `172.31.12.2` | `/30` | R1 `Gi0/1` | `172.31.12.1` | Global |
| `172.31.13.0/30` | R1 `Gi0/0` | `172.31.13.1` | `/30` | R3 `Gi0/1` | `172.31.13.2` | Global |
| `172.31.13.0/30` | R3 `Gi0/1` | `172.31.13.2` | `/30` | R1 `Gi0/0` | `172.31.13.1` | Global |
| `172.31.23.0/30` | R2 `Gi0/0` | `172.31.23.1` | `/30` | R3 `Gi0/0` | `172.31.23.2` | Global |
| `172.31.23.0/30` | R3 `Gi0/0` | `172.31.23.2` | `/30` | R2 `Gi0/0` | `172.31.23.1` | Global |

## Loopbacks, OSPF Router-IDs and VRFs

| Device | Loopback0 / mask | OSPF Router-ID | PE VRF-side OSPF neighbor ID seen by CE | VRF / RD / RT |
| --- | --- | --- | --- | --- |
| R1 (PE) | `10.0.0.1/32` | `10.0.0.1` | `1.1.1.10` (CE-DCI) | `CLIENT` / `65000:1` / `65000:100` import+export |
| R2 (PE) | `10.0.0.2/32` | `10.0.0.2` | `2.2.2.10` (CE-TUNIS) | `CLIENT` / `65000:2` / `65000:100` import+export |
| R3 (PE) | `10.0.0.3/32` | `10.0.0.3` | `3.3.3.10` (CE-MAHDIA and CE-DJERBA) | `CLIENT` / `65000:3` / `65000:100` import+export |
| CE-DCI | Not documented | `1.1.1.1` | Not applicable | Not documented |
| CE-TUNIS | Not documented | `2.2.2.2` | Not applicable | Not documented |
| CE-MAHDIA | Not documented | `3.3.3.3` | Not applicable | Not documented |
| CE-DJERBA | Not documented | `4.4.4.4` | Not applicable | Not documented |

PE `Loopback0` addresses are global BGP/LDP IDs. The CE Router-IDs are not documented as loopbacks. The `*.10` IDs above are observed OSPF neighbor IDs, not documented loopback addresses.

## FortiGate design-only discrepancy

The **initial** Figure 2.8 (not the deployed lab) shows FortiGate `port1` toward the CE, `port2` toward the LAN, and `port3` toward the Datacenter server or Tunis test PC. Its firewall–CE table assigns `172.16.1.2`, `172.16.2.2`, `172.16.3.2`, `172.16.4.2` to FortiGate and the corresponding `.1` to each CE. The implemented pfSense tables and CE output reverse those assignments: **pfSense is `.1`; CE `Gi0/0` is `.2`**. The implemented values are used in this plan. No FortiGate deployment or FortiGate configuration is documented.
