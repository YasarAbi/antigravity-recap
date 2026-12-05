# AntiGravity Recap 2026

[![License: MIT](https://img.shields.io/badge/License-MIT-ff6b4a.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-5eead4.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-a78bfa.svg)](#quick-start--h%C4%B1zl%C4%B1-ba%C5%9Flang%C4%B1%C3%A7)
[![Languages: EN / TR](https://img.shields.io/badge/UI-EN%20%7C%20TR-faf8f5.svg)](#features--%C3%B6zellikler)

> **100% local, zero-dependency, audio-reactive 9:16 Year in Review for Google Antigravity (EN / TR).**  
> **Google Antigravity kullanımın için %100 yerel, bağımlılıksız, müziğe tepkili 9:16 yıl sonu özeti (TR / EN).**

**Live Interactive Demo:** [yasarabi.github.io/antigravity-recap](https://yasarabi.github.io/antigravity-recap/) *(includes client-side `JSON` loader — zero data ever leaves your browser)*

---

## Features / Özellikler

- **9:16 Vertical Cinema Reel (Mobile & PC):** Full-bleed Story/Reels experience on phones, framed in an ambient dark cinema stage on desktop — with auto-play progress rail, tap left/right navigation, swipe gestures, and a full **Bento** overview toggle.
- **Dual Live Themes (`GLASS | TOPO`):** Instantly switch between **Apple Keynote / Liquid Glass 2026** (luminous prism aurora + frosted optical glass) and **Spotify-2026 Thermal Topographic** (dark heat-map contours + film grain) right in the top bar.
- **Audio-Reactive Engine (`--music` & Live MP3 Drop):** Ships with a built-in Web Audio ambient synth pulse, or load any `.mp3` / `.wav` track live via the `♪` button (or bake it into the standalone HTML with `--music`).
- **Interactive Guess-to-Reveal Quizzes:** Guess your #1 project and your most-repeated catchphrase before the big reveal.
- **365-Day Thermal Heatmap & 24h Circadian Clock:** Visualize your peak coding hour, longest streak, and full 52-week shipping rhythm.
- **3D Holographic Archetype Trading Card:** Tilt-reactive prismatic foil collectible card dynamically generated from your 2026 stats.
- **Native PNG Poster Studio:** Export crisp `9:16 Story (1080×1920)` or `16:9 Wide (1200×675)` cards in *Thermal Dark* or *Warm Paper* — with one-click **Privacy Shield** to redact project names before sharing.
- **Zero Dependencies & 100% Local:** Runs purely on Python 3 standard library. Reads `~/.gemini/antigravity` in read-only mode; personal `output/` files are gitignored.

---

## Quick Start / Hızlı Başlangıç

```bash
git clone https://github.com/YasarAbi/antigravity-recap.git
cd antigravity-recap

# Generate your 2026 recap (opens automatically in your browser)
python recap.py

# Start directly in English
python recap.py --lang en

# Embed your own MP3 track for audio-reactive playback
python recap.py --music path/to/track.mp3

# Preview with sample data (no Antigravity install needed)
python recap.py --demo --lang en
```

### CLI Options / Komut Satırı Seçenekleri

| Flag | Default | Description |
| :--- | :--- | :--- |
| `--year` | `2026` | Target year to analyze / Analiz edilecek yıl |
| `--lang` | `tr` | Initial UI language (`tr` or `en`) / Başlangıç dili |
| `--theme` | `liquid` | Initial theme (`liquid` Apple Liquid Glass or `thermal` Topographic) / Başlangıç teması |
| `--name` | OS user | Custom display handle on your recap / Ekranda görünecek isim |
| `--music` | `none` | Optional `.mp3`/`.wav`/`.ogg` track embedded for audio-reactive playback |
| `--data-dir` | `~/.gemini/antigravity` | Custom Antigravity app data path |
| `--out-dir` | `./output` | Output directory for generated `.html` and `.json` |
| `--demo` | `false` | Generate using built-in sample dataset |
| `--no-open` | `false` | Do not auto-open browser after generation |
| `--build-docs` | `false` | Rebuild `docs/index.html` demo for GitHub Pages |

---

## What It Analyzes / Neleri Analiz Eder?

Reads locally in **read-only mode** from `~/.gemini/antigravity`:
1. `conversation_summaries.db` — conversations, step counts, workspaces, timestamps, subagent runs.
2. `brain/<id>/.system_generated/logs/transcript.jsonl` — token telemetry (input, cache hits, output), tool calls, model usage, thinking depth, active marathon durations, and prompt DNA.
3. `annotations/*.pbtxt` — clean human-readable mission titles.
4. `brain/<id>/` & `mcp/` — markdown/image artifact counts and connected MCP servers.

---

## Project Structure

```text
antigravity-recap/
├── recap.py                  # Zero-dependency Python 3 parser & generator CLI
├── template/
│   └── recap_template.html   # Bilingual 9:16 Thermal Topographic Reel + Bento + Poster Studio
├── docs/
│   └── index.html            # Live demo build for GitHub Pages (+ local JSON drop)
├── output/                   # Gitignored personal output (recap-2026.html & .json)
├── LICENSE                   # MIT
└── README.md
```

---

## License

MIT — fork it, customize it, share your 2026 orbit.
