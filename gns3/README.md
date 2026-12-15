# GNS3 Project Files

No runnable GNS3 project, Cisco IOS image, pfSense image or raw packet capture was supplied with the report. The repository contains the report-derived topology and verification images, not a ready-to-run simulation.

## If a project is added later

1. Place a sanitized `.gns3` project file in this directory. Do not place appliance images, runtime files or snapshots here in Git.
2. In GNS3, use **File > Open Project** and select the `.gns3` file. Configure the local appliance images separately; the report identifies Cisco IOS `advipservices` / `adventerprisek9` feature sets and pfSense `2.7.2-RELEASE` (`amd64`). It does not identify an exact Cisco IOS or GNS3 version.
3. Use the [addressing plan](../topology/addressing-plan.md) and [verification commands](../verification/verification-commands.md) to reconstruct and validate the documented topology. VPCS is used for the Datacenter server and Tunis PC1 in the report.
4. Keep credentials, private exports and packet captures out of Git. Put any reviewed, sanitized configuration text under `configs/`; keep diagrams under `topology/` and test evidence under `verification/`.

The `.gitignore` excludes common appliance images, portable `.gns3project` archives and GNS3 runtime directories. A small, sanitized `.gns3` project file is not ignored. The original report is not stored in this repository.
