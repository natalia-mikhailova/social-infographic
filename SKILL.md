---
name: social-infographic
description: >-
  Generate crisp multi-format infographics in light and dark engineering themes
  for LinkedIn, Instagram, TikTok, YouTube Shorts, Telegram, and X (Twitter)
  from articles, posts, audits, or technical notes. Use when the user asks for
  an infographic, social visual, split-screen comparison, architecture diagram,
  or checklist card.
---

# Social Infographic Generator (Multi-Format PNG)

Turns technical posts, audits, comparisons, or workflows into publication-ready PNG infographics across social media aspect ratios using clean HTML/CSS templates and headless Chrome rendering.

## Supported Formats (`--format`)

| Preset | Dimensions | Aspect | Best For | Safe Zones |
| :--- | :--- | :--- | :--- | :--- |
| `portrait` *(default)* | `1080 × 1350` | `4:5` | LinkedIn (feed / carousel), Instagram Feed, Threads | Standard `64px` padding |
| `vertical` | `1080 × 1920` | `9:16` | TikTok (photo carousels), Instagram Reels / Stories, YouTube Shorts | Top `180px`, Bottom `260px` |
| `square` | `1080 × 1080` | `1:1` | Telegram, X (Twitter), Instagram Grid, Slack/Notion embeds | Compact `44px × 52px` |
| `landscape` | `1920 × 1080` | `16:9` | X (Twitter) wide cards, YouTube, blog hero / OG covers | Wide `48px × 64px` |

Pass `--format all` to render all 4 formats at once.

## Templates

Choose the layout that best fits the content:

1. **Split-Screen Comparison** ([split-screen.html](./references/split-screen.html))
   - Best for: Before vs. After, Legacy vs. Modern, Human vs. Bot, Problem vs. Fix, Bad Config vs. Good Config.
   - Structure: Header → 2 comparison cards (green/neutral left vs. red/alert right, each with a bottom status bar) → 3-column Callout Bar.

2. **Flow & Checklist** ([flow-checklist.html](./references/flow-checklist.html))
   - Best for: System architectures, 3-step pipelines, SOPs, standards, and audit scorecards.
   - Structure: Header → 3-Step Architecture/Process row → 4-item Verification Checklist → 3-column Callout Bar.

## Content & Copy Rules

- **Language:** Default to **English** for social/LinkedIn/blog visuals unless the user explicitly requests another language.
- **Strict Fit (Zero Clipping):** Each format has fixed dimensions with `overflow: hidden`. Keep copy tight so it works across all aspect ratios:
  - **Overline badge:** 2–4 words, uppercase (e.g., `SYSTEM ARCHITECTURE`, `TECHNICAL AUDIT`).
  - **Headline:** ≤ 55 characters (max 2 lines).
  - **Subtitle:** ≤ 110 characters (1–2 lines).
  - **Card items / diagnostic rows:** Short, scannable phrases (≤ 45–55 characters per line).
  - **Callout bar:** 3 concise columns (`Title + 1-line description`).
- **Code Blocks:** Use `font-variant-ligatures: none` (already set in CSS) and keep snippets to 2–6 short lines.

## Workflow

### 1. Populate Template
Read the chosen template from `./references/`, replace all `{{PLACEHOLDER}}` tokens with topic-specific content, and save the populated HTML to `<artifact_dir>/scratch/<slug>.html` (or a workspace scratch path if requested).

### 2. Render PNG(s)
Run the bundled zero-dependency renderer:

```bash
python3 /Users/natalia/.gemini/config/skills/social-infographic/scripts/render.py \
  "<input.html>" \
  --out-dir "<output_dir>" \
  --format portrait \
  --theme both
```

- `--format` accepts `portrait`, `vertical`, `square`, `landscape`, or `all` (default: `portrait`).
- `--theme` accepts `light`, `dark`, or `both` (default: `both`).
- Outputs `<slug>_<format>_<theme>.png`.
- If macOS sandbox blocks Chrome headless (Crashpad/Keychain), re-run with `BypassSandbox: true`.

### 3. Visual QA (Mandatory)
Inspect every generated PNG with `read_file`:
- Confirm **zero text clipping** at card edges and bottom status bars.
- Confirm **safe zones** on `vertical` (9:16) so top/bottom platform UI won't cover key text.
- Confirm **balanced spacing** and crisp readability on mobile.
- If anything clips or wraps awkwardly, tighten the copy or adjust CSS in the scratch HTML and re-render.

### 4. Deliver
Provide clickable `file://` links to the final PNG(s) (and copy to `~/Downloads/` if the user asks).
