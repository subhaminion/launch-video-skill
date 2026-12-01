<div align="center">

# 🎬 Launch Video

### Make an Apple / Linear-grade product launch film — from a prompt.

Kinetic typography, animated product UI, and cuts that land on the beat.
Rendered frame-by-frame from HTML, so every scene is deterministic and editable in seconds.

<br/>

[![Built as a Claude Skill](https://img.shields.io/badge/Built%20as%20a-Claude%20Skill-6c4df6?style=for-the-badge)](https://claude.com/claude-code)
[![Output](https://img.shields.io/badge/Output-1920×1080%20MP4-111?style=for-the-badge)](#)
[![Render time](https://img.shields.io/badge/Render-~4%20min%20on%202%20cores-111?style=for-the-badge)](#)

<br/>

<!-- Native inline player (GitHub attachment) — press play for sound 🔊 -->
<video src="https://github.com/user-attachments/assets/206b5930-10e3-4043-97eb-47270493b166" poster="https://github.com/subhaminion/launch-video-skill/raw/main/assets/preview-poster.jpg" controls width="760"></video>

<sub>▶ The full 70-second Loominote launch film — press play for sound. Music: *Action Sport Upbeat* by BeryPurc (Pixabay).</sub>

<sub>Not loading? [Open the file directly →](loominote-film/Loominote_launch.mp4)</sub>

</div>

<br/>

---

## What this is

**Launch Video** is a [Claude](https://claude.com/claude-code) skill that writes and renders a polished product launch film for you. You give it a product (name, tagline, a few features — or just a URL); it storyboards a 13-beat arc, recreates your UI as animated mockups, syncs the scene cuts to a music track, and ships two MP4s: one scored, one silent.

No video editor. No After Effects. No stock templates. Every frame is **HTML drawn at a timestamp `t`**, screenshotted with headless Chrome, and encoded with ffmpeg — so renders are reproducible, and re-rendering one scene takes seconds.

> The clip above is a real film made with this skill for a sample product, **Loominote** (an AI meeting-notes app). The UI, copy, data and motion were all generated — nothing was shot or hand-edited.

<br/>

## See it in action

The film playing above lives in [`loominote-film/`](loominote-film/) — the scored cut, the silent cut, and its full source (`film.html` + `render.py`). It's the reference build: 70 seconds, 13 scenes, all the motion patterns in one place. Prefer no music? Grab [`Loominote_launch_silent.mp4`](loominote-film/Loominote_launch_silent.mp4).

<br/>

## Quick start

The easiest path is to just ask Claude:

```
Make a launch video for <my product> using the launch-video skill.
Here's the track I want to use: <music file>.
```

Claude will ask for the essentials once (product, features, brand, UI, audio), storyboard the film, build it scene by scene, and hand you both MP4s with a note on what's a placeholder.

Prefer to drive it yourself? The full method lives in [`skill-launch-video/SKILL.md`](skill-launch-video/SKILL.md).

<br/>

## How it works

```
 product + music
        │
        ▼
 ┌──────────────┐   analyze reference, build a beat grid,
 │  storyboard  │   place every cut on a drum hit
 └──────┬───────┘
        ▼
 ┌──────────────┐   each scene is a pure function of time t
 │  film.html   │   → kinetic type + recreated, animated UI
 └──────┬───────┘
        ▼
 ┌──────────────┐   render.py screenshots every frame with
 │   render     │   headless Chrome  ·  round(t*30) → exact frame counts
 └──────┬───────┘
        ▼
 ┌──────────────┐   assemble.sh joins scenes + lays music under them
 │  assemble    │   → scored.mp4  +  silent.mp4  +  QA contact sheet
 └──────────────┘
```

Because scenes are pure functions of `t` (no CSS animations, HTML rebuilt every frame), you can re-render a single scene after a copy tweak and reassemble in seconds — no re-rendering the whole film.

<br/>

## What's in this repo

| Folder | What it is |
|---|---|
| [`skill-launch-video/`](skill-launch-video/) | **The skill.** `SKILL.md` is the full method; `scripts/`, `templates/` and `examples/` are everything it uses. |
| [`loominote-film/`](loominote-film/) | The finished demo film (scored + silent) and its source — read `film.html` to see all 13 patterns. |
| [`next-video/`](next-video/) | A starter template + scripts to kick off your next film. |
| `music/` | The demo's track (kept local — see the note below). |

<br/>

## The 13-beat arc

Most launches fit this storyboard. Every pattern is implemented in the Loominote film, so you can copy scene functions directly.

| # | Role | What happens on screen |
|---|------|------|
| 1 | **Tease** | Black, drifting blurred brand orbs; *"Introducing"* tightens into place |
| 2 | **Promise** | White; the hero headline builds word by word, key phrase in gradient |
| 3 | **Core loop** | Three cards — input · live process · output — scale in with a slow push |
| 4 | **Hero word** | A giant word blurs in; an AI feature, a glowing icon, a prompt typing a real question |
| 5 | **Proof** | Lines fan out to source nodes; the answer streams in with citation chips |
| 6 | **Outcome** | The "job done" UI: a checklist ticks, the cursor hits the CTA, success |
| 7 | **Pivot** | A full brand-gradient statement line |
| 8 | **Breadth** | Dark dotted grid of secondary features |
| 9 | **Reach** | Integrations named as text pills (never third-party logos) |
| 10 | **Action** | One huge CTA pill; cursor glides in, presses, ripples out |
| 11 | **Platform** | A phone rises, counters count up, rows stagger in |
| 12 | **Tagline** | Animated vertical-stripe gradient; the tagline on two lines |
| 13 | **Close** | Black; the wordmark blurs in, store chip, fade out |

<br/>

## Requirements

- **ffmpeg**
- **Python 3** with `playwright` (and `librosa` if there's music)
- **Chrome / Chromium** (system Chrome, or `python3 -m playwright install chromium`)
- **Node / npm** for fonts — `npm i @fontsource/plus-jakarta-sans @fontsource/jetbrains-mono` in the working folder

<br/>

## Craft principles

A few of the rules that make the output read as *designed*, not generated:

- **Cut hard, and on the beat.** Phase changes inside a scene land on hits too.
- **Everything gets an entrance** — staggered 0.1–0.2s apart. Nothing just appears.
- **Every scene breathes** with slow camera motion (1 → 1.04).
- **Alternate light and dark.** The brand gradient is for emphasis only: key words, CTAs, statements.
- **Keep the UI alive with `t`** — timers, waveforms, count-ups, typing at 24–60 chars/s.
- **Match a reference's rhythm and craft — never its brand, colors, or wording.**

<br/>

## License

The code, skill, scripts and templates are **MIT** — see [LICENSE](LICENSE).

The Loominote film, its brand and the music inside it are **excluded**: watch and study them freely, but don't republish them or pass them off as your own. The track — *Action Sport Upbeat* by **BeryPurc** (Pixabay) — ships only baked into the film; the raw file is kept out of this repo per Pixabay's license. Full details are in [LICENSE](LICENSE).

<br/>

---

<div align="center">

Built with [Claude Code](https://claude.com/claude-code) · Made by [BinaryVlue](https://github.com/subhaminion)

**If this helped you ship a launch, a ⭐ goes a long way.**

</div>
