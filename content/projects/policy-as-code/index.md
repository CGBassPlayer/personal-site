---
title: Policy as Code
date: 2026-09-12
summary: A policy service that evaluates Rego bundles over an HTTP API, with every policy tested before it merges.
category: Platform
role: Creator
active: 2026
stack:
  - Open Policy Agent
  - Rego
  - Python
  - FastAPI
  - Docker
weight: 7
---

## What I did

Two parts. `gl-policies` holds Rego policies, one package per domain, each with a co-located test file and linted with Regal in CI, so nothing merges without coverage. `gl-policy-api` is a FastAPI service in front of an OPA sidecar: FastAPI validates requests and shapes responses, and OPA does all of the evaluation.
