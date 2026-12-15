# pfSense Firewall Summary

## Status and scope

Four pfSense instances were deployed in GNS3: **pfSense-DCI**, **pfSense-TUNIS**, **pfSense-MAHDIA** and **pfSense-DJERBA**. The report identifies **pfSense 2.7.2-RELEASE (amd64)**, a FreeBSD-based firewall/router. Interfaces and IPs were assigned through the console at first boot; filtering and NAT were configured through the web interface and FreeBSD shell. The report does not include an export, rule IDs, rule order, service ports, exact NAT entries or routing commands. The generic dashboard in Figure 2.7 is not evidence of project-specific settings.

Sources: report §§ 1.3, 1.5, 2.2, 2.6.6, 3.1–3.6 and 3.8–3.9; Tables 3.2–3.5.

## Visual references

| Image | Caption |
| --- | --- |
| [pfSense-DCI interfaces](../../docs/assets/pfsense-datacenter-interfaces.png) | Table 3.2: WAN, LAN and DMZ. |
| [pfSense-TUNIS interfaces](../../docs/assets/pfsense-tunis-interfaces.png) | Table 3.3: WAN, LAN and DMZ. |
| [pfSense-MAHDIA interfaces](../../docs/assets/pfsense-mahdia-interfaces.png) | Table 3.4: WAN and LAN only. |
| [pfSense-DJERBA interfaces](../../docs/assets/pfsense-djerba-interfaces.png) | Table 3.5: WAN and LAN only. |
| [WAN reserved-network fix](../../docs/assets/pfsense-wan-reserved-networks.png) | Section 3.9.1 text: disable private/bogon blocking on the private WAN; not a GUI screenshot. |
| [Security requirements](../../docs/assets/firewall-security-requirements.png) | Section 2.2.1 text: isolation, explicit filtering and source-preserving outbound NAT; requirements are not applied-rule screenshots. |
| [Generic pfSense dashboard](../../docs/assets/pfsense-dashboard.png) | Figure 2.7: Wikimedia illustration, not the lab configuration; external identifiers and example IPs are redacted. |

### Initial architecture proposal (Figure 2.8)

![Initial architecture proposal retained as a pfSense reference](architecture-proposed.png)

*The report’s original proposal is preserved for comparison; it is not a pfSense configuration screenshot. Its firewall–CE `.1`/`.2` assignments are reversed relative to the implemented pfSense lab. The [addressing plan](../../topology/addressing-plan.md) records the deployed pfSense values.*

## Interfaces

| Appliance | WAN `em0` | LAN `em1` | OPT1/DMZ `em2` |
| --- | --- | --- | --- |
| pfSense-DCI | `172.16.1.1/30` → CE-DCI `Gi0/0` | `10.10.10.1/24` → Cloud1 | `10.10.20.1/24` → Serveur (VPCS) |
| pfSense-TUNIS | `172.16.2.1/30` → CE-TUNIS `Gi0/0` | `10.20.10.1/24` → Cloud2 | `10.20.20.1/24` → PC1 (VPCS) |
| pfSense-MAHDIA | `172.16.3.1/30` → CE-MAHDIA `Gi0/0` | `10.30.10.1/24` → Cloud3 | Not deployed |
| pfSense-DJERBA | `172.16.4.1/30` → CE-DJERBA `Gi0/0` | `10.40.10.1/24` → Cloud4 | Not deployed |

## Filtering and security policy

| Area | Documented behavior or requirement |
| --- | --- |
| Stateful filtering | Each firewall applies explicit rules between LAN, DMZ (where present) and WAN; only necessary exchanges are intended to be allowed. Exact allow/deny entries, protocols and ports are not shown. |
| Internal LANs | The policy requires each internal LAN to be inaccessible from other sites. The captured negative test is CE-DJERBA → Datacenter LAN gateway `10.10.10.1`: `0/5` replies. It does not prove every LAN pair. |
| Datacenter DMZ | The report explicitly says the Datacenter DMZ is accessible from other sites; the server is `10.10.20.10`. The report’s summary states access from all three branches, but only Datacenter → Tunis is shown end-to-end. |
| Tunis DMZ | PC1 is `10.20.20.10`; the Datacenter server reached it. No exact rule or broader access matrix for the Tunis DMZ is shown. |
| WAN reserved networks | On **every** pfSense, disable **Block private networks** and **Block bogon networks** under **Interfaces > WAN > Reserved Networks**. This was the documented fix for private-backbone traffic being blocked by default. The report distinguishes this from a WAN facing the Internet. |

The policy’s wording is that only a DMZ, when present, is exposed; it specifically names the Datacenter DMZ as explicitly allowed. No rule list is supplied to reconstruct the complete policy.

## NAT

| Setting | Documented details |
| --- | --- |
| Inter-site outbound NAT | The requirement is to preserve real source addresses so that remote firewalls can filter accurately. The report identifies manual outbound NAT as the mechanism for selecting inter-site flows that must not be translated. |
| Other NAT | No outbound rule entries, NAT mappings, translated addresses, port forwards or Internet NAT policy are shown. The report mentions automatic, hybrid, manual and disabled modes in general; it does not publish a complete appliance configuration. |

## Routing and VPN

| Setting | Documented details |
| --- | --- |
| Default routing | Default routes on the firewalls are listed as an implementation objective. The report does not print commands, configured gateways or metrics. WAN-side CE addresses are `172.16.1.2`, `172.16.2.2`, `172.16.3.2` and `172.16.4.2` respectively; these are documented interface addresses, not quoted default-route settings. |
| OSPF | OSPF is documented between CE and PE routers, not on pfSense. No pfSense dynamic-routing configuration is shown. |
| VPN | No pfSense VPN tunnel, peer, phase settings or VPN policy is documented. MPLS L3VPN is the backbone service; inter-site IPsec encryption is listed as a future improvement. |

See the [addressing plan](../../topology/addressing-plan.md) and [verification commands](../../verification/verification-commands.md).
