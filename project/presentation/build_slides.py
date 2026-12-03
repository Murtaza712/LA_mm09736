#!/usr/bin/env python3
"""Render Manim scenes with --save_sections, stitch into one video, and generate slides.html."""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

QUALITY_DIRS = {
    "l": "480p15",
    "m": "720p30",
    "h": "1080p60",
}

DEFAULT_SCENES = [
    "Scene01Intro",
    "Scene02PartA1",
    "Scene03PartA2",
    "Scene04PartA3A4",
    "Scene05PartB1B2",
    "Scene06PartB3B4",
    "Scene07PartC",
    "Scene08PartD1D4",
    "Scene09PartD2D3",
]

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>MATH 205 · Applied Project 5: Game Sprite and Camera</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 100%;
    height: 100%;
    background: #000000;
    overflow: hidden;
    font-family: "Cascadia Code", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    user-select: none;
  }

  .stage {
    position: relative;
    width: 100vw;
    height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #000000;
  }

  video {
    width: 100%;
    height: 100%;
    object-fit: contain;
    background: #000000;
  }

  .hud {
    position: fixed;
    bottom: 18px;
    left: 50%;
    transform: translateX(-50%);
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 8px 16px;
    border-radius: 999px;
    background: rgba(10, 10, 12, 0.80);
    border: 1px solid rgba(255, 255, 255, 0.14);
    backdrop-filter: blur(10px);
    color: #94a3b8;
    font-size: 13px;
    opacity: 0;
    transition: opacity 0.25s ease;
    z-index: 20;
  }

  body:hover .hud, .hud.visible {
    opacity: 1;
  }

  .hud button {
    background: rgba(255, 255, 255, 0.08);
    color: #f1f5f9;
    border: 1px solid rgba(255, 255, 255, 0.12);
    border-radius: 999px;
    padding: 4px 12px;
    font-size: 12px;
    font-weight: 600;
    cursor: pointer;
    font-family: inherit;
    white-space: nowrap;
  }
  .hud button:hover { background: rgba(255, 255, 255, 0.18); }

  .slide-title {
    color: #f1f5f9;
    font-weight: 600;
    min-width: 240px;
    text-align: center;
    white-space: nowrap;
  }

  .slide-num {
    font-family: "Cascadia Code", monospace;
    color: #22d3ee;
    font-weight: 700;
    white-space: nowrap;
  }

  .progress {
    position: fixed;
    bottom: 0;
    left: 0;
    height: 3px;
    background: linear-gradient(90deg, #22d3ee, #22c55e);
    transition: width 0.3s ease;
    z-index: 30;
  }
</style>
</head>
<body>

<div class="stage" id="stage">
  <video id="vid" src="__VIDEO_SRC__" preload="auto" playsinline></video>
</div>

<div class="progress" id="progress"></div>

<div class="hud visible" id="hud">
  <button onclick="prevSlide()">← Prev</button>
  <span class="slide-num" id="slideNum">1 / __COUNT__</span>
  <span class="slide-title" id="slideTitle">Loading...</span>
  <button id="playPauseBtn" onclick="togglePlay()">⏸ Pause (P)</button>
  <button onclick="replaySlide()">↻ Replay (R)</button>
  <button onclick="nextSlide()">Next →</button>
  <button onclick="toggleFS()">⛶ Fullscreen (F)</button>
</div>

<script>
  const SLIDES = __SLIDES_JSON__;

  const vid = document.getElementById("vid");
  const slideNum = document.getElementById("slideNum");
  const slideTitle = document.getElementById("slideTitle");
  const progress = document.getElementById("progress");
  const hud = document.getElementById("hud");
  const playPauseBtn = document.getElementById("playPauseBtn");

  function syncPlayBtn() {
    playPauseBtn.textContent = vid.paused ? "▶ Play (P)" : "⏸ Pause (P)";
  }

  function togglePlay() {
    if (vid.paused) {
      if (vid.currentTime >= SLIDES[idx].end - 0.05) {
        vid.currentTime = SLIDES[idx].start;
      }
      vid.play().catch(() => {});
    } else {
      vid.pause();
    }
    syncPlayBtn();
    showHudBriefly();
  }

  vid.addEventListener("play", syncPlayBtn);
  vid.addEventListener("pause", syncPlayBtn);

  let idx = 0;
  let hideTimer = null;

  function showHudBriefly() {
    hud.classList.add("visible");
    clearTimeout(hideTimer);
    hideTimer = setTimeout(() => hud.classList.remove("visible"), 2200);
  }

  function updateUI() {
    slideNum.textContent = `${idx + 1} / ${SLIDES.length}`;
    slideTitle.textContent = SLIDES[idx].title;
    progress.style.width = `${((idx + 1) / SLIDES.length) * 100}%`;
  }

  function playSlide(i) {
    idx = Math.max(0, Math.min(SLIDES.length - 1, i));
    updateUI();
    vid.currentTime = SLIDES[idx].start;
    vid.play().catch(() => {});
    showHudBriefly();
  }

  function nextSlide() {
    if (!vid.paused && vid.currentTime < SLIDES[idx].end - 0.15) {
      vid.currentTime = SLIDES[idx].end;
      vid.pause();
      return;
    }
    if (idx < SLIDES.length - 1) playSlide(idx + 1);
  }

  function prevSlide() {
    if (idx > 0) playSlide(idx - 1);
    else playSlide(0);
  }

  function replaySlide() {
    playSlide(idx);
  }

  function toggleFS() {
    if (!document.fullscreenElement) document.documentElement.requestFullscreen();
    else document.exitFullscreen();
  }

  function tick() {
    if (!vid.paused && vid.currentTime >= SLIDES[idx].end) {
      vid.pause();
      vid.currentTime = SLIDES[idx].end;
    }
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);

  document.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight" || e.key === " " || e.key === "Enter") {
      e.preventDefault();
      nextSlide();
    } else if (e.key === "ArrowLeft" || e.key === "Backspace") {
      e.preventDefault();
      prevSlide();
    } else if (e.key === "p" || e.key === "P") {
      togglePlay();
    } else if (e.key === "r" || e.key === "R") {
      replaySlide();
    } else if (e.key === "f" || e.key === "F") {
      toggleFS();
    }
  });

  document.getElementById("stage").addEventListener("click", () => nextSlide());

  vid.addEventListener("loadedmetadata", () => playSlide(0));
  updateUI();
  showHudBriefly();
</script>
</body>
</html>
"""


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-q", "--quality", choices=["l", "m", "h"], default="l")
    parser.add_argument("--skip-render", action="store_true", help="Stitch already-rendered sections")
    parser.add_argument("scenes", nargs="*", default=DEFAULT_SCENES)
    args = parser.parse_args()

    root = Path(__file__).resolve().parent
    manim_bin = root / ".venv" / "bin" / "manim"
    res_dir = QUALITY_DIRS[args.quality]
    fps = {"l": "15", "m": "30", "h": "60"}[args.quality]

    if not args.skip_render:
        cmd = [str(manim_bin), "--save_sections", f"-q{args.quality}", str(root / "slides_manim.py"), *args.scenes]
        print("Running:", " ".join(cmd))
        subprocess.run(cmd, cwd=root, check=True)

    sec_dir = root / "media" / "videos" / "slides_manim" / res_dir / "sections"
    concat_entries = []
    slides = []
    t_cursor = 0.0

    # Normalize each section clip to exact CFR so seeking & timestamps stay frame-accurate
    norm_dir = root / "media" / "videos" / "slides_manim" / res_dir / "norm_sections"
    norm_dir.mkdir(parents=True, exist_ok=True)

    for scene in args.scenes:
        manifest_path = sec_dir / f"{scene}.json"
        if not manifest_path.exists():
            print(f"Missing manifest: {manifest_path}", file=sys.stderr)
            sys.exit(1)
        sections = json.loads(manifest_path.read_text())
        for sec in sections:
            src_clip = sec_dir / sec["video"]
            norm_clip = norm_dir / sec["video"]
            subprocess.run(
                [
                    "ffmpeg", "-y", "-loglevel", "error",
                    "-i", str(src_clip),
                    "-r", fps,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                    "-g", fps, "-keyint_min", fps,
                    "-pix_fmt", "yuv420p", "-an",
                    str(norm_clip),
                ],
                check=True,
            )
            dur = probe_duration(norm_clip)
            start = round(t_cursor + 0.02, 3) if t_cursor > 0 else 0.0
            end = round(t_cursor + max(dur - 0.10, 0.20), 3)
            slides.append({
                "title": sec["name"],
                "start": start,
                "end": end,
            })
            concat_entries.append(f"file '{norm_clip}'")
            t_cursor += dur

    concat_file = root / "concat_list.txt"
    concat_file.write_text("\n".join(concat_entries) + "\n")

    out_mp4_name = f"presentation_{res_dir}.mp4"
    out_mp4 = root / out_mp4_name
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "concat", "-safe", "0",
            "-i", str(concat_file),
            "-c", "copy",
            str(out_mp4),
        ],
        check=True,
    )

    html_out = (
        HTML_TEMPLATE
        .replace("__VIDEO_SRC__", out_mp4_name)
        .replace("__COUNT__", str(len(slides)))
        .replace("__SLIDES_JSON__", json.dumps(slides, indent=4))
    )
    (root / "slides.html").write_text(html_out)
    print(f"Built {out_mp4} ({t_cursor:.2f}s) and {root / 'slides.html'} with {len(slides)} sub-steps.")


if __name__ == "__main__":
    main()
