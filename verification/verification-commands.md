# Verification Commands and Observed Results

Source: report §§ 3.3–3.8 and 3.9.1. Commands below are shown as in the report unless marked otherwise. Timers, counters and latency are snapshots, not fixed pass criteria. The report’s summary claims Datacenter access from all branches; the only detailed host-to-host test shown is Datacenter → Tunis. No separate Mahdia/Djerba end-to-end host test or complete LAN isolation matrix is shown.

## Visual evidence

These PNGs are direct crops of CLI text printed in the report, not recreated terminal screenshots. The LDP neighbor image joins two report-page crops with a white separator. The [pfSense summary](../configs/pfsense/README.md) documents the deployed firewalls; the CLI images below are router/VPCS evidence, not pfSense GUI screenshots.

| Image | Caption |
| --- | --- |
| [CE-DCI CLI](ce-datacenter-cli.png) | Interfaces, OSPF neighbor and printed self-ping. |
| [CE-TUNIS CLI](ce-tunis-cli.png) | Interfaces, OSPF neighbor and printed self-ping. |
| [CE-MAHDIA CLI](ce-mahdia-cli.png) | Interfaces, OSPF neighbor and printed self-ping. |
| [CE-DJERBA CLI](ce-djerba-cli.png) | Interfaces, OSPF neighbor and printed self-ping. |
| [R1 OSPF neighbors](ospf-neighbors-r1.png) | Core neighbors and CE-DCI adjacency. |
| [R3 OSPF neighbors](ospf-neighbors-r3.png) | Core neighbors and Mahdia/Djerba CE adjacencies. |
| [R1 LDP neighbors](ldp-neighbors.png) | R2 and R3 sessions across report pages 40–41. |
| [R1 LDP bindings](ldp-bindings.png) | Loopback labels and `imp-null`. |
| [BGP VPNv4 summaries](bgp-vpnv4.png) | R1, R2 and R3 received-prefix counts. |
| [R3 VRF routing table](vrf-client-routing-table.png) | Datacenter/Tunis DMZ and Mahdia/Djerba LAN routes. |
| [Datacenter → Tunis ping](ping-datacenter-to-tunis.png) | Five VPCS replies. |
| [Datacenter → Tunis traceroute](traceroute-datacenter-to-tunis.png) | Seven-hop VPCS trace through pfSense-DCI and pfSense-TUNIS. |
| [LAN isolation](lan-isolation.png) | CE-DJERBA → Datacenter pfSense LAN gateway; `0/5`. |
| [pfSense WAN reserved-network fix](../docs/assets/pfsense-wan-reserved-networks.png) | Section 3.9.1 report text; not a pfSense GUI screenshot. |

## 1. CE interfaces and OSPF neighbors

Run on CE-DCI, CE-TUNIS, CE-MAHDIA and CE-DJERBA:

```text
show ip interface brief
show ip ospf neighbor
```

| CE | `Gi0/0` / `Gi0/1` | OSPF neighbor ID (PE VRF side) | Neighbor address | Observed state |
| --- | --- | --- | --- | --- |
| CE-DCI | `172.16.1.2` / `172.20.1.1` | `1.1.1.10` | `172.20.1.2` | `FULL/DR` |
| CE-TUNIS | `172.16.2.2` / `172.20.2.1` | `2.2.2.10` | `172.20.2.2` | `FULL/DR` |
| CE-MAHDIA | `172.16.3.2` / `172.20.3.1` | `3.3.3.10` | `172.20.3.2` | `FULL/DR` |
| CE-DJERBA | `172.16.4.2` / `172.20.4.1` | `3.3.3.10` | `172.20.4.2` | `FULL/BDR` |

All four CEs showed `Gi0/0` and `Gi0/1` `up/up`; `Gi0/2` and `Gi0/3` were unassigned and `administratively down/down`. The OSPF neighbors were observed on `Gi0/1`. The IDs above are not documented as loopback addresses.

## 2. Backbone OSPF and LDP

Run on R1, R2 and R3 (R1 and R3 captures are shown):

```text
show ip ospf neighbor
show mpls ldp neighbor
show mpls ldp bindings
```

- R1 showed R3 `10.0.0.3` via `172.31.13.2` on `Gi0/0` and R2 `10.0.0.2` via `172.31.12.2` on `Gi0/1`, both `FULL/DR`; CE-DCI `1.1.1.1` via `172.20.1.1` on `Gi0/2` was `FULL/BDR`.
- R3 showed R2 `10.0.0.2` via `172.31.23.1` on `Gi0/0` and R1 `10.0.0.1` via `172.31.13.1` on `Gi0/1`, both `FULL/BDR`; CE-DJERBA `4.4.4.4` via `172.20.4.1` on `Gi0/3` was `FULL/DR`; CE-MAHDIA `3.3.3.3` via `172.20.3.1` on `Gi0/2` was `FULL/BDR`.
- R1 LDP peers `10.0.0.2:0` (`Gi0/1`, source `172.31.12.2`) and `10.0.0.3:0` (`Gi0/0`, source `172.31.13.2`) were `State: Oper`. The local LDP ID was `10.0.0.1:0`. The report says all three core links had operational LDP sessions.

R1 `show mpls ldp bindings` excerpt:

| Prefix | Local binding | Remote binding shown |
| --- | --- | --- |
| `10.0.0.1/32` | `imp-null` | `19` from both `10.0.0.2:0` and `10.0.0.3:0` |
| `10.0.0.2/32` | `18` | `imp-null` from `10.0.0.2:0`; `18` from `10.0.0.3:0` |
| `10.0.0.3/32` | `20` | `18` from `10.0.0.2:0`; `imp-null` from `10.0.0.3:0` |

## 3. MP-iBGP VPNv4

Run on R1, R2 and R3:

```text
show bgp vpnv4 unicast all summary
show bgp vpnv4 unicast all
```

The report captures **`... all summary`**; it does not show a full `... all` table. The latter is the requested inspection form for VPNv4 route entries, not a claimed captured result. Look for the other two PEs as neighbors, AS `65000` and numeric `State/PfxRcd` greater than zero; `Idle` or `Active` is not an established session.

| Router | Local BGP Router-ID | Neighbor → received prefixes |
| --- | --- | --- |
| R1 | `10.0.0.1` | `10.0.0.2` → `2`; `10.0.0.3` → `4` |
| R2 | `10.0.0.2` | `10.0.0.1` → `2`; `10.0.0.3` → `4` |
| R3 | `10.0.0.3` | `10.0.0.1` → `2`; `10.0.0.2` → `2` |

## 4. VRF routing table

Run on R3 (captured in the report); the corresponding command is also relevant on R1 and R2, but their VRF route output is not shown.

```text
show ip route vrf CLIENT
```

| R3 route | Source / metric | Next hop | Interface |
| --- | --- | --- | --- |
| `10.10.20.0/24` | BGP `[200/20]` | `10.0.0.1` | Not shown |
| `10.20.20.0/24` | BGP `[200/20]` | `10.0.0.2` | Not shown |
| `10.30.10.0/24` | OSPF `E2` `[110/20]` | `172.20.3.1` | `GigabitEthernet0/2` |
| `10.40.10.0/24` | OSPF `E2` `[110/20]` | `172.20.4.1` | `GigabitEthernet0/3` |

The first two are Datacenter/Tunis DMZ routes; the last two are Mahdia/Djerba LAN routes. The report describes OSPF/BGP redistribution; presence of a route alone does not show firewall permission.

## 5. Connectivity and isolation

### CE self-ping (as printed)

| CE | Command printed in the report | Observed result |
| --- | --- | --- |
| CE-DCI | `ping 172.16.1.2` | `100% (5/5)` |
| CE-TUNIS | `ping 172.16.2.2` | `100% (5/5)` |
| CE-MAHDIA | `ping 172.16.3.2` | `100% (5/5)` |
| CE-DJERBA | `ping 172.16.4.2` | `100% (5/5)` |

Each target is that CE’s **own** `Gi0/0` address. Although the Datacenter prose describes this as pfSense connectivity, the command does not independently test the pfSense gateway; that gateway is `172.16.1.1` for Datacenter (the corresponding branch gateways are in the [addressing plan](../topology/addressing-plan.md)).

### Datacenter DMZ → Tunis DMZ (VPCS)

From `Serveur` (`10.10.20.10`) to `PC1` (`10.20.20.10`):

```text
ping 10.20.20.10
trace 10.20.20.10
```

Five ping replies were recorded with `ttl=58`. The trace reached the destination in seven hops:

| Hop | Address | Role |
| --- | --- | --- |
| 1 | `10.10.20.1` | pfSense-DCI DMZ |
| 2 | `172.16.1.2` | CE-DCI |
| 3 | `172.20.1.2` | R1 interface toward CE-DCI |
| 4 | `172.20.2.2` | R2 interface toward CE-TUNIS |
| 5 | `172.16.2.2` | CE-TUNIS |
| 6 | `172.16.2.1` | pfSense-TUNIS WAN |
| 7 | `10.20.20.10` | PC1 (destination) |

The final hop showed `ICMP type:3, code:3, Destination port unreachable`, not a failed ping. The report notes that core transit addresses were not visible as IP hops in this trace. Cisco IOS uses `traceroute` (e.g. `traceroute 10.20.20.10`); the report actually shows VPCS `trace`, not an IOS traceroute capture. No reverse-direction test is shown.

### Datacenter LAN isolation (Cisco IOS)

From CE-DJERBA:

```text
ping 10.10.10.1
```

Observed: `.....`, `Success rate is 0 percent (0/5)`. The target is the Datacenter LAN gateway, not its DMZ server. This is the single explicit negative isolation test shown; it does not establish that every site-to-site LAN flow was tested.

## 6. pfSense troubleshooting check

If private-backbone traffic is blocked, the report’s fix was to disable **Block private networks** and **Block bogon networks** on each pfSense under **Interfaces > WAN > Reserved Networks**. This is specific to the private WAN in the report, not a general Internet-facing recommendation.
