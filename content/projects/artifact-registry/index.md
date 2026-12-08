---
title: Private Artifact Registry
date: 2026-12-04
summary: A self-hosted package registry managed entirely as code, with CI logging in through GitHub OIDC instead of stored passwords.
category: Infrastructure
role: Creator
active: 2026 – present
stack:
  - Terraform
  - Artifact Keeper
  - GitHub Actions
  - OIDC
weight: 8
---

## What I did

Terraform manages the registry's repositories, permissions and instance settings, with separate state per concern and `prevent_destroy` on every repository. A small reusable GitHub Action exchanges a workflow's OIDC token for a short-lived registry token. Identity mappings are generated for each repo in the organisation, so no registry credentials are stored in CI.
