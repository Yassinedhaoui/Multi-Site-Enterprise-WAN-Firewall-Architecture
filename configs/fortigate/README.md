# FortiGate Firewall Summary

## Status

**FortiGate was planned, not deployed.** The original Next Step requirements called for a next-generation firewall (FortiGate) at each site. For the GNS3 implementation it was replaced by **pfSense**, because a virtual FortiGate image usable in the simulation environment was unavailable. The report retains migration to FortiGate as the option for a real production deployment. No FortiGate appliance, version, policy export, CLI configuration or applied settings are documented.

Sources: report §§ 1.3, 1.6, 2.6.6, 2.7 and 3.9.2; Figure 2.8 (initial design) and Table 2.7 (firewall comparison).

![Initial proposed architecture showing FortiGate at each site](../../topology/architecture-proposed.png)

*Figure 2.8 is a design-only image; FortiGate was not deployed in the lab.*

## Initial design only

Figure 2.8 depicts FortiGate at each site. The table inside that figure assigns the following `port1` addresses toward the CE; these are **design values only** and must not be mistaken for deployed pfSense WAN addresses.

| Site | FortiGate `port1` toward CE (design) | `port2` toward LAN | `port3` endpoint shown |
| --- | --- | --- | --- |
| Datacenter | `172.16.1.2/30` | Internal LAN | Server |
| Tunis | `172.16.2.2/30` | Internal LAN | PC-BR1 (design label) |
| Mahdia | `172.16.3.2/30` | Internal LAN | Not shown |
| Djerba | `172.16.4.2/30` | Internal LAN | Not shown |

The figure’s firewall–CE table assigns the corresponding `.1` addresses to the CE. In the implemented lab, pfSense WAN is `.1` and CE `Gi0/0` is `.2`; see the [addressing plan](../../topology/addressing-plan.md). The initial figure does not give FortiGate `port3` IPs; the implemented Tunis VPCS is named `PC1`.

## Rules, NAT, routing and VPN

| Area | What the report documents |
| --- | --- |
| Firewall rules / security policies | The project required LAN/DMZ segmentation and explicit filtering; internal LANs should not be reachable from other sites, while the Datacenter DMZ should be accessible from branches. No FortiGate policy, action, object, address group, service or port is shown. |
| NAT | NAT and preservation of real inter-site source addresses were project requirements. The report describes pfSense’s manual outbound NAT mechanism, not a FortiGate NAT policy; no FortiGate NAT entries are shown. |
| Routing | The project called for OSPF and default routes on site firewalls. The report documents OSPF between CE/PE and does not provide a FortiGate default route, static route or dynamic-routing configuration. |
| VPN | No FortiGate IPsec/SSL VPN tunnel, peer, phase or policy is documented. Inter-site IPsec encryption above MPLS is listed as a future improvement. |
| NGFW features | Application inspection and integrated SD-WAN are mentioned in the FortiGate comparison, not configured or tested. Finer application filtering and IDS/IPS are future improvements. |

The actual firewall implementation is summarized in [pfSense](../pfsense/README.md); do not treat its documented settings as FortiGate configuration.
