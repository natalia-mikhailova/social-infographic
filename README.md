# Social Infographic Skill

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-2ea44f.svg)](#requirements)
[![Themes: Light & Dark](https://img.shields.io/badge/Themes-Light%20%26%20Dark-111827.svg)](#examples-light--dark)

Finding a clean, relevant illustration for a technical post often takes longer than writing the post itself. Stock photos look generic, and manually tweaking boxes in Figma or Canva for every platform eats up hours.

**`social-infographic`** is a zero-dependency AI agent skill that turns **your post, technical notes, audit, or any article URL** into crisp, engineering-style PNG infographics — rendered in both **light** and **dark** themes across all major social media aspect ratios.

## Supported Platforms & Formats

| Preset | Resolution | Aspect | Platforms |
| :--- | :--- | :--- | :--- |
| `portrait` *(default)* | `1080 × 1350` | `4:5` | **LinkedIn** (feed & carousel), **Instagram Feed**, **Threads** |
| `vertical` | `1080 × 1920` | `9:16` | **TikTok**, **Instagram Reels / Stories**, **YouTube Shorts** *(with top/bottom safe zones)* |
| `square` | `1080 × 1080` | `1:1` | **Telegram**, **X (Twitter)**, **Instagram Grid** |
| `landscape` | `1920 × 1080` | `16:9` | **X (Twitter)** wide cards, **YouTube**, blog hero / OG covers |

## Examples (Light & Dark)

| Light Theme (`4:5` Portrait) | Dark Theme (`4:5` Portrait) |
| :---: | :---: |
| ![Light Theme Example](./examples/example_portrait_light.png) | ![Dark Theme Example](./examples/example_portrait_dark.png) |

## What's Inside

```text
social-infographic/
├── SKILL.md                    # Agent instructions, copy limits & QA workflow
├── references/
│   ├── split-screen.html       # Side-by-side comparison (Before/After, Shipped/Gaps)
│   └── flow-checklist.html     # 3-step architecture flow + 4-item checklist
├── scripts/
│   └── render.py               # Zero-dependency headless Chrome PNG renderer
└── examples/                   # Sample rendered outputs
```

## Installation

Install in one command via the Skills CLI:

```bash
npx skills add natalia-mikhailova/social-infographic
```

Or clone directly into your agent's skills directory (for example `~/.gemini/config/skills/` or `.agents/skills/`):

```bash
git clone https://github.com/natalia-mikhailova/social-infographic.git ~/.gemini/config/skills/social-infographic
```

### Requirements
- **Python 3.8+** (standard library only — no `pip install` needed)
- **Google Chrome** or **Chromium** installed on macOS or Linux

## Usage

### 1. Via Your AI Agent
Just paste a draft post, bullet points, or a URL and ask:
- *"Turn this post into a LinkedIn infographic (light and dark)."*
- *"Package this article into infographics for all social formats: `<URL>`"*
- *"Make a 9:16 TikTok comparison card from these audit notes."*

The agent extracts the core message, enforces character limits so nothing clips, renders the PNGs, and visually inspects the output.

### 2. Standalone CLI (`scripts/render.py`)
You can also render any populated HTML file directly from the terminal:

```bash
# Render default 4:5 portrait (light + dark)
python3 scripts/render.py path/to/infographic.html --out-dir ./dist

# Render all 4 formats (portrait, vertical, square, landscape) in both themes
python3 scripts/render.py path/to/infographic.html --out-dir ./dist --format all --theme both
```

### CLI Options
- `--out-dir`: Output directory for generated PNGs (defaults to the input HTML directory).
- `--format`: `portrait` | `vertical` | `square` | `landscape` | `all` (default: `portrait`).
- `--theme`: `light` | `dark` | `both` (default: `both`).

## License

MIT — see [LICENSE](./LICENSE) for details.
