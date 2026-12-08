---
title: Goodwin Labs Platform
date: 2026-10-20
summary: A homelab run like a small platform team, with Proxmox provisioning, NetBox as the source of truth, and everything deployed through Git.
category: Infrastructure
role: Sole engineer
active: 2026 – present
stack:
  - Terraform
  - Ansible
  - Proxmox
  - NetBox
  - Komodo
  - Docker Compose
  - Python
weight: 1
---

## What I did

- **Provisioning:** Terraform builds Proxmox VMs and LXCs, registers them in NetBox and creates their DNS records. New servers are requested through GitHub issues, so a request is reviewed like any other change.
- **Configuration:** a shared Ansible collection of roles for Docker hosts and Compose stacks, backups to object storage on a systemd timer, and service registration in NetBox.
- **Deployment:** application stacks live in one repo, and a push to `main` triggers a Komodo sync that redeploys only the stacks that changed.
- **Inventory:** a Python sync copies UniFi Network devices, VLANs, cables and wireless data into NetBox, and ships as a package.
- **Monitoring:** uptime and response-time checks run on the self-hosted runners and commit their results and badges to a repo, with outages tracked as issues.
