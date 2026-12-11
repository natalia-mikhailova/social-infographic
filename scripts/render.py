#!/usr/bin/env python3
"""Render multi-format social infographic HTML to PNG via headless Chrome/Chromium."""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

FORMATS = {
    "portrait": (1080, 1350),   # 4:5  LinkedIn, IG Feed, Threads
    "vertical": (1080, 1920),   # 9:16 TikTok, Reels, Stories, Shorts
    "square": (1080, 1080),     # 1:1  Telegram, X, IG Grid
    "landscape": (1920, 1080),  # 16:9 X Wide, YouTube, Blog cover
}

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
]


def find_chrome() -> str:
    for candidate in CHROME_CANDIDATES:
        if os.path.isabs(candidate) and os.path.exists(candidate):
            return candidate
        found = shutil.which(candidate)
        if found:
            return found
    raise FileNotFoundError(
        "No Chrome/Chromium binary found. Install Google Chrome or Chromium."
    )


def render_variant(
    chrome: str,
    html_path: Path,
    out_png: Path,
    fmt: str,
    theme: str,
) -> None:
    width, height = FORMATS[fmt]
    uri = f"{html_path.resolve().as_uri()}?theme={theme}&format={fmt}"
    with tempfile.TemporaryDirectory(prefix="social_infographic_") as user_data_dir:
        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--user-data-dir={user_data_dir}",
            f"--screenshot={out_png}",
            f"--window-size={width},{height}",
            "--hide-scrollbars",
            uri,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0 or not out_png.exists():
            raise RuntimeError(
                f"Chrome render failed ({fmt}/{theme}): {result.stderr.strip()}"
            )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Render multi-format social infographic HTML to PNG."
    )
    parser.add_argument("html", type=Path, help="Path to populated HTML file")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Output directory (defaults to input HTML directory)",
    )
    parser.add_argument(
        "--format",
        choices=[*FORMATS.keys(), "all"],
        default="portrait",
        help="Target social media format (default: portrait)",
    )
    parser.add_argument(
        "--theme",
        choices=["light", "dark", "both"],
        default="both",
        help="Theme variant to render (default: both)",
    )
    args = parser.parse_args()

    html_path = args.html.resolve()
    if not html_path.exists():
        print(f"Error: HTML file not found: {html_path}", file=sys.stderr)
        return 1

    out_dir = (args.out_dir or html_path.parent).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    chrome = find_chrome()
    formats = list(FORMATS.keys()) if args.format == "all" else [args.format]
    themes = ["light", "dark"] if args.theme == "both" else [args.theme]
    stem = html_path.stem

    for fmt in formats:
        for theme in themes:
            out_png = out_dir / f"{stem}_{fmt}_{theme}.png"
            render_variant(chrome, html_path, out_png, fmt, theme)
            w, h = FORMATS[fmt]
            print(f"Rendered ({w}x{h}): {out_png}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
