# Doomsday · MCU Watch Orders (Nuvio / Stremio addon)

**Install in Nuvio:** Settings → Addons → paste this URL:

https://mendopc.github.io/doomsday-nuvio/manifest.json

## What you get

- **Full Saga (Release Order)**: all 60 movies, series and specials; filter by Phase 1–6 or Infinity/Multiverse Saga
- **Road to Doomsday**: the essentials going into Avengers: Doomsday
- **Movies (Release Order)** and **Movies (Timeline Order)**
- **Series (Release Order)**

The Avengers: Doomsday entry shows a countdown to Dec 18, 2026, refreshed daily by a GitHub Action.

It's a catalog only: streams come from the addons and plugins you already use, and Nuvio tracks what you've watched.

## How it works

build.py holds the lists and writes static JSON into docs/, which GitHub Pages serves. Edit the lists in build.py and commit; the Action rebuilds docs/ automatically.
