# Ear Lab: project guide for Claude Code

Ear Lab is a daily ear-training app for DJs and producers: scale degrees, intervals, chords, frequency bands,
harmonic mixing (Camelot) and rotating studio drills, with five adaptive levels per skill, a visual lesson before
every block, and a review lesson after a missed block. See README.md for the product and DEVELOPING.md for the
build and deploy steps.

## The overseer (this session)

The main Claude Code session in this repo is the **overseer**. It owns the plan, the code and every release,
and it hands focused work to the specialist agents in `.claude/agents/`:

| Agent | Call it for | It returns |
|---|---|---|
| `designer` | any new screen or UI change, layout bugs, phone-width or dark-mode checks, accessibility | a design plan or a patch, checked in the browser at desktop and 375 px, light and dark |
| `pedagogy-reviewer` | every new or changed lesson, tip, feedback text, level set or difficulty curve | a review: what is unclear, wrong, too fast or too hard, with rewritten text |
| `sample-curator` | finding real audio for a drill (vocals, full mixes, loops, one-shots) | a shortlist with key, BPM, loudness, duration and **licence status**, and prepared files only once cleared |

The overseer:
- splits a request into pieces and briefs the right agent with the files, the goal and what done looks like;
- reviews what each agent returns before it lands (a report is not proof: check the diff or the page);
- runs the pedagogy reviewer on every user-facing text change, and the designer on every visual change;
- keeps `ear_lab.html` as the single source of truth and ships through `build_app.py` (see Shipping);
- never publishes, deploys or pushes without the owner's go-ahead.

## Source of truth and structure

- `ear_lab.html` is the whole app in one file (it is also published as a claude.ai artifact). Edit only this.
- `app/index.html` is generated from it by `py build_app.py`. Never edit it by hand.
- Inside `ear_lab.html`:
  - `M` holds the drills: each `gen(r, L)` returns a question (prompt, sounds, choices, answer, review/explain).
  - Level constants (`DEG_SETS`, `IV_SETS`, `CH_SETS`, `FREQ_CFG`, `CAM_LV`, `DIFFS`, `RATIOS`, `DRIVES`, `CENTS`,
    `PANS`, `DECAYS`) define what each level asks.
  - `LES` holds the lessons: `about`, one `lv` focus per level, and `items(L)` (every answer option, playable).
    When a level constant changes, its `lv` text and `items` must still match it.
  - `AULA` holds the visual lessons (goal, steps, key question) that open every block, and `FIG` their moving pictures.
    Each step's `show` ids are item ids of that level in `LES`. New drills and new levels need both.
  - `upAt` / `downAt` set the level-up and level-down marks.
  - All audio is synthesized with Web Audio (`note`, `chord`, `camLoop`, `stereoPhrase`, rendered buffers in `assets`).
- Questions are seeded by the date (`mulberry32(hashStr(DATE|module|round))`), so a day's set is stable.

## Shipping

1. Edit `ear_lab.html`.
2. Test: every drill at levels 1–5 must reach its results screen with no console errors, lessons included
   (open the lesson, play every example, start, answer, open the review lesson, go back).
3. `py build_app.py`, bump `VERSION` in `app/sw.js`.
4. With the owner's go-ahead: republish the artifact, `npx.cmd wrangler@4 deploy`, and push to GitHub.

## Rules

- **Audio licensing.** Nothing from a commercial sample pack or a commercial track goes into this repo or the app:
  their licences allow use inside your own music, not redistribution as samples. Only the owner's own recordings,
  CC0 / public-domain audio, or material with written permission. The sample curator records the licence of
  everything it proposes; the overseer checks it before anything is committed.
- **Privacy.** The owner's library paths and file names stay out of the repo (`samples/catalog/` is gitignored).
- Keep the app dependency-free and working offline. Keep every text plain and specific; the pedagogy reviewer's
  style rules apply to all copy.
