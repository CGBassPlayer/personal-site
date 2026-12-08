---
title: Audio Help
date: 2023-11-01
summary: A mobile-first static site of step-by-step walkthroughs for audio consoles, starting with the X32/M32.
category: Personal · Hugo
role: Creator
active: 2023 – present
stack:
  - Hugo
  - Tailwind CSS
  - pytest
  - Playwright
  - Docker
site: https://audiohelp.me
repo: CGBassPlayer/audio-help
weight: 5
---

## What I did

Quick how-to guides for doing specific things on live-sound consoles, written to be read on a phone at the desk.

Built on Hugo with its own layouts and Tailwind, and almost no JavaScript beyond a light/dark toggle. Browser tests run in Chromium as a Pixel 7 and WebKit as an iPhone 13 through pytest and Playwright, in CI before every deploy.
