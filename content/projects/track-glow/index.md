---
title: Track Glow
date: 2026-11-01
summary: Syncs home lights with the flag in a live NASCAR race, driving WLED strips and Home Assistant scenes.
category: Personal · Python
role: Creator
active: 2026 – present
stack:
  - Python
  - WLED
  - Home Assistant
  - Docker
repo: CGBassPlayer/track-glow
weight: 2
---

## What I did

Track Glow watches a live race feed and turns the room green, yellow, red or checkered with the track. It drives WLED controllers (including spanned and synced multi-controller setups), shows a lap progress bar and can trigger Home Assistant scenes.

One process runs the engine and a web UI for setup. It runs as a desktop app with a tray launcher or as a headless Docker server, and a replay mode loops a demo race so it can be tested without a live event.
