---
title: Ephemeral GitHub Actions Runners
date: 2026-09-13
summary: Autoscaling self-hosted GitHub Actions runners on one Docker host, with no Kubernetes. Each job gets a fresh runner.
category: Infrastructure
role: Creator
active: 2026
stack:
  - Go
  - Docker
  - GitHub Actions
weight: 6
---

## What I did

A Go service built on GitHub's `actions/scaleset` library that scales runners up and down with the job queue. Each runner has its own isolated Docker-in-Docker sidecar and is destroyed after a single job, so builds never share state. It registers at the organisation level through a GitHub App, so no long-lived tokens are involved.
