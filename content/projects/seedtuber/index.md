---
title: SeedTuber
date: 2023-07-01
summary: Seeds PeerTube live streams headlessly, locally or anywhere in the world, from a single container.
category: Open source · Python
role: Creator
active: 2023
stack:
  - Python
  - Docker
  - PeerTube
repo: CGBassPlayer/seedtuber
weight: 10
---

## What I did

A containerised watcher that polls a PeerTube instance for live videos and opens headless browsers to seed them, helping the peer-to-peer network carry a stream. The poll interval and the browser limit are set through environment variables, and the image is published to GitHub Container Registry.
