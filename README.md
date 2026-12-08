# Character Bible & Continuity — Claude, Muse AI, ChatGPT, Gemini & Antigravity

Keep a recurring character recognizably the same across every shot of a series — lidi, dialog, horror, or anything else. Build a layered character bible with explicit tolerances (Locked / Flexible / Story-changing), a per-shot continuity ledger (story day, costume/hair/prop state, emotion, camera angle, approved take, rejected drift), a 5-paragraph prompt bundle with a reference pack first, and one identity anchor per person with strict reference-role separation.

- **Rule zero:** never build a character from another character's asset, template, or reference image. The skill exists because of one real failure: in the "Pohon Pisang" horror series, Agus looked like Diki on screen, because Agus was built from Diki's asset and template instead of from his own bible. The name was right; the face was wrong.
- **The ledger is the memory of the series.** One row per shot, filled before the shot is rendered and updated after approval. Change is a state, never a redesign: a sleeve torn in Part 1 shot 05 stays torn in every later row until the story cleans it.
- **One character, many serials.** The same bible serves every serial the character appears in — only the scene, the style paragraph, and the flexible traits change. Ledgers are per serial; bibles are per character.
- **Proven on:** the "Pohon Pisang" horror series (3 parts, ~700 seconds, Agus / Mbah Kamil / Siti) and the lidi series (Diki).

## Free edition (this repo)

This is the free edition (v1). It contains the complete system: `SKILL.md` (the 11-section workflow), all 5 templates (`BIBLE_TEMPLATE.md`, `LEDGER_TEMPLATE.md`, `LEDGER_TEMPLATE.csv`, `PROMPT_BUNDLE.md` with a worked Agus example, `DRIFT_CHECK.md`), the ledger validator `scripts/ledger_check.py` (Python stdlib only, 8 checks) with its 11 tests, one worked bible (`references/BIBLE_DIKI.md`, lidi/dialog stickman), and the reference pack guide (`references/REFERENCE_PACK.md`).

The worked horror bibles (`references/BIBLE_AGUS.md`, `references/BIBLE_MBAH_KAMIL.md`, `references/BIBLE_SITI.md` starter) and the worked 12-row ledger (`references/LEDGER_CONTOH.md`, Pohon Pisang Parts 1–3) are **not** in this repo — they are in the complete edition.

## Complete edition ($2 on Agensi.io)

The complete edition adds the worked horror bibles and the worked ledger: https://www.agensi.io/skills/character-bible-continuity

## Structure

```
├── SKILL.md                 # Workflow + operating rules (read this first)
├── README.md                # This file
├── LICENSE.md               # MIT License
├── ATTRIBUTION.md           # Credit to the adapted source (calesthio, MIT)
├── .gitignore               # Ignores Python bytecode caches
├── references/
│   ├── BIBLE_DIKI.md        # Worked full bible — Diki, lidi/dialog stickman
│   └── REFERENCE_PACK.md    # Reference pack guide + "do-not-generate" sheet
├── templates/
│   ├── BIBLE_TEMPLATE.md    # Blank bible (Locked / Flexible / Story-changing)
│   ├── LEDGER_TEMPLATE.md   # Blank ledger (markdown table)
│   ├── LEDGER_TEMPLATE.csv  # Blank ledger (CSV, machine-readable)
│   ├── PROMPT_BUNDLE.md     # 5-paragraph bundle template + worked example
│   └── DRIFT_CHECK.md       # Drift review checklist + one-variable fix log
└── scripts/
    ├── ledger_check.py      # Ledger validator (Python stdlib only)
    └── tests/
        └── test_ledger_check.py  # 11 tests for the validator
```

## How to use

1. Install this folder as a skill in Claude, Muse AI, ChatGPT, Gemini, or Antigravity.
2. Ask for a character bible: give it one character and their job in the story, and the skill guides it from the three layers and the identity anchor to the reference pack, the ledger, and the drift review loop.
3. Run the validator on every part's ledger before calling the part done: `python3 scripts/ledger_check.py <ledger.csv>` — zero open `rejected` rows, zero missing `approved_take`, story days in order.

## Origin & credit

Original work, written from scratch by Ade Nurcahya Dandika (© 2026, MIT). The workflow pattern is adapted from **generative-media-skills** (skill `character-design-continuity`) by **calesthio** (https://github.com/calesthio/generative-media-skills, MIT License, Copyright (c) 2026 generative-media-skills contributors) — the original text was NOT copied; the pattern (layered bible with tolerances, per-shot continuity ledger, prompt as a 5-paragraph bundle, reference pack first) was adapted. The original MIT license text is reproduced in `ATTRIBUTION.md`.

## License

MIT License — Copyright (c) 2026 Ade Nurcahya Dandika. See `LICENSE.md`.

## More Skills from the Same Creator

- **Stickman World Unstoppable Shorts — Claude, Muse AI, ChatGPT & Gemini** (free) — vertical 9:16 animated shorts with cute 3D stickman characters, a stylized 3D cartoon world, and professional camera moves. https://github.com/shadowxrimuru/Melek-ilmu-stickman-shorts-claude
- **Oyen Stick Figure Shorts — Claude, Muse AI, ChatGPT & Gemini** (free) — vertical 9:16 stick-figure Shorts: a thin-line blue figure under a full moon, a minimalist house, and big bilingual text (Indonesian + English). https://github.com/shadowxrimuru/Oyen-stick-figure-shorts-Claude-Muse-ai-cgpt-Gemini-
- **Stickman World Unstoppable Shorts — Claude, Muse AI, ChatGPT & Gemini** ($2) — the complete edition on Agensi.io. https://www.agensi.io/skills/stickman-world-unstoppable-shorts
- **Oyen Stick Figure Shorts — Claude, Muse AI, ChatGPT & Gemini** ($2) — the complete edition on Agensi.io. https://www.agensi.io/skills/oyen-stick-figure-shorts-claude-muse-ai-chatgpt-gemini
- **Animated Short Film Studio — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — make a vertical 9:16 animated short film from a raw idea to a finished MP4: character sheets, story bible, keyframes, shot plans, Indonesian TTS narration, ffmpeg assembly. https://github.com/shadowxrimuru/Animated-short-film-studio-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **YouTube Chapter Clipper — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — turn a YouTube video into meaningful chapter clips: semantic chapter map, frame-accurate cuts, batch English → Indonesian subtitles, bilingual SRT, burned subtitles. https://github.com/shadowxrimuru/YouTube-chapter-clipper-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Animated Short Film Studio — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the technical notes (CATATAN-TEKNIS.md) not in the free version. https://www.agensi.io/skills/animated-short-film-studio-claude-muse-ai-chatgpt-gemini-antigravity
- **YouTube Chapter Clipper — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the technical notes (CATATAN-TEKNIS.md) not in the free version. https://www.agensi.io/skills/youtube-chapter-clipper-claude-muse-ai-chatgpt-gemini-antigravity
- **Horror Village Video AI Portrait — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — Indonesian village horror videos in 9:16: 8 characters, 3-layer scenes, jumpscare timing, blood-drip titles, TAMAT ending with aqidah correction. https://github.com/shadowxrimuru/Horror-village-video-ai-portrait-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Horror Village Video AI Landscape — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — Indonesian village horror videos in 16:9: 8 characters, 3-layer scenes, jumpscare timing, blood-drip titles, TAMAT ending with aqidah correction, for long-form YouTube. https://github.com/shadowxrimuru/Horror-village-video-ai-landscape-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Horror Village Video AI Portrait — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete asset libraries (70 buildings, 7 vegetation, 6 PNG assets) and the complete 107-movement vocabulary. https://www.agensi.io/skills/horror-village-video-ai-portrait
- **Horror Village Video AI Landscape — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete asset libraries (70 buildings, 7 vegetation, 6 PNG assets) and the complete 107-movement vocabulary. https://www.agensi.io/skills/horror-village-video-ai-landscape
- **Animated Story Shorts 3D World — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — a ~60 s vertical animated story short in the "2D characters in a colourful 3D world" style, rendered with three.js inside Remotion: Indonesian village world, stickman characters, measured look values, look-match loop. https://github.com/shadowxrimuru/Animated-story-shorts-3d-world-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Animated Story Shorts 3D World — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete audio synthesis system (templates/audio) not in the free version. https://www.agensi.io/skills/animated-story-shorts-3d-world
- **Kinetic Typography Reels — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — kinetic typography reels for Reels and Shorts: Indonesian syllable karaoke, three original WebGL layers, shape-continuity transitions, music from the same timeline, rendered with three.js inside Remotion. https://github.com/shadowxrimuru/Kinetic-typography-reels-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Kinetic Typography Reels — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($6) — the complete edition on Agensi.io, with the complete audio synthesis system (templates/audio) not in the free version. https://www.agensi.io/skills/kinetic-typography-reels
- **Character Bible & Continuity — Claude, Muse AI, ChatGPT, Gemini & Antigravity** (free) — keep a recurring character recognizably the same across every shot of a series: layered bible with Locked / Flexible / Story-changing tolerances, per-shot continuity ledger with a Python validator, 5-paragraph prompt bundle, reference pack guide. https://github.com/shadowxrimuru/Character-bible-continuity-Claude-Muse-ai-ChatGPT-Gemini-Antigravity
- **Character Bible & Continuity — Claude, Muse AI, ChatGPT, Gemini & Antigravity** ($2) — the complete edition on Agensi.io, with the worked horror bibles (Agus, Mbah Kamil, Siti starter) and the worked 12-row ledger from the "Pohon Pisang" series not in the free version. https://www.agensi.io/skills/character-bible-continuity
