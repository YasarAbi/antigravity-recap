<div align="center">

# AntiGravity Recap 2026

**English** · [Türkçe](README.tr.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-4f46e5.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-06b6d4.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-ec4899.svg)](#quick-start)
[![UI: EN | TR](https://img.shields.io/badge/UI-EN%20%7C%20TR-111827.svg)](#features)

**100% local, zero-dependency, audio-reactive 9:16 Year in Review for Google Antigravity.**

[Live Interactive Demo](https://yasarabi.github.io/antigravity-recap/) *(client-side `JSON` loader included — your data never leaves your browser)*

<br />

<p align="center">
  <img src="assets/screenshots/preview-cover.jpg" width="248" alt="AntiGravity Recap 2026 Cover — Liquid Glass" />
  &nbsp;&nbsp;
  <img src="assets/screenshots/preview-tokens.jpg" width="248" alt="Token Universe — Billion-scale context flow" />
  &nbsp;&nbsp;
  <img src="assets/screenshots/preview-missions.jpg" width="248" alt="Hall of Fame — Unforgettable missions" />
</p>

</div>

---

## Features

- **Dual Live Themes (`GLASS | TOPO`):** Switch instantaneously between **Apple Keynote / Liquid Glass 2026** (luminous prism aurora + frosted optical glass) and **Spotify-2026 Thermal Topographic** (dark heat-map contours + film grain).
- **9:16 Vertical Cinema Reel (Mobile & PC):** Full-bleed Story/Reels experience on phones, framed in an ambient cinema stage on desktop — with auto-play progress rail, tap left/right navigation, swipe gestures, and a full **Bento** overview toggle.
- **Bundled Audio-Reactive Soundtrack:** Ships with `running_toward_the_sun.mp3` baked in by default so the liquid light rings and topographic contours pulse live to the beat. Drop any custom `.mp3` / `.wav` live via the `♪` button, pass `--music`, or use `--no-music` for the built-in ambient synth.
- **Interactive Guess-to-Reveal Quizzes:** Guess your #1 project and your most-repeated signature word before the big reveal.
- **365-Day Thermal Heatmap & 24h Circadian Clock:** Visualize your peak coding hour, longest streak, and full 52-week shipping cadence.
- **3D Holographic Archetype Trading Card:** Tilt-reactive collectible foil card dynamically generated from your 2026 stats.
- **Native PNG Poster Studio:** Export crisp `9:16 Story (1080×1920)` or `16:9 Wide (1200×675)` cards in *Liquid Glass*, *Thermal Dark*, or *Warm Paper* — with one-click **Privacy Shield** to redact project names before sharing.
- **Zero Dependencies & 100% Local:** Runs purely on Python 3 standard library. Reads `~/.gemini/antigravity` in read-only mode; personal `output/` files are gitignored.

---

## Quick Start

```bash
git clone https://github.com/YasarAbi/antigravity-recap.git
cd antigravity-recap

# Generate your 2026 recap (opens automatically in your browser with bundled soundtrack)
python recap.py --lang en

# Start in Turkish
python recap.py --lang tr

# Start with Spotify-2026 Thermal Topographic theme
python recap.py --theme thermal

# Embed your own custom MP3 track
python recap.py --music path/to/track.mp3

# Preview with synthetic demo data (no Antigravity install needed)
python recap.py --demo --lang en
```

### CLI Options

| Flag | Default | Description |
| :--- | :--- | :--- |
| `--year` | `2026` | Target year to analyze |
| `--lang` | `tr` | Initial UI language (`tr` or `en`) |
| `--theme` | `liquid` | Initial visual theme (`liquid` Apple Liquid Glass or `thermal` Topographic) |
| `--name` | OS user | Custom display handle on your recap |
| `--music` | Bundled MP3 | Custom `.mp3`/`.wav`/`.ogg` track to embed for audio-reactive playback |
| `--no-music` | `false` | Skip bundled soundtrack and use built-in Web Audio ambient synth |
| `--data-dir` | `~/.gemini/antigravity` | Custom Antigravity app data directory |
| `--out-dir` | `./output` | Output directory for generated `.html` and `.json` |
| `--demo` | `false` | Generate using built-in synthetic sample dataset |
| `--no-open` | `false` | Do not auto-open browser after generation |
| `--build-docs` | `false` | Rebuild `docs/index.html` demo for GitHub Pages |

---

## What It Analyzes

Reads locally in **read-only mode** from `~/.gemini/antigravity`:
1. `conversation_summaries.db` — conversations, step counts, workspaces, timestamps, subagent runs.
2. `brain/<id>/.system_generated/logs/transcript.jsonl` — token telemetry (input, cache hits, output), tool calls, model usage, thinking depth, active marathon durations, and prompt DNA.
3. `annotations/*.pbtxt` — clean human-readable mission titles.
4. `brain/<id>/` & `mcp/` — markdown/image artifact counts and connected MCP servers.

---

## Project Structure

```text
antigravity-recap/
├── recap.py                         # Zero-dependency Python 3 parser & generator CLI
├── template/
│   └── recap_template.html          # Bilingual 9:16 Liquid Glass & Thermal Reel + Bento + Poster Studio
├── docs/
│   ├── index.html                   # Live demo build for GitHub Pages (+ local JSON drop)
│   └── running_toward_the_sun.mp3   # Default audio-reactive soundtrack
├── output/                          # Gitignored personal output (recap-2026.html & .json)
├── LICENSE                          # MIT
├── README.md                        # English documentation
└── README.tr.md                     # Turkish documentation
```

---

## License

MIT — fork it, customize it, share your 2026 orbit.
