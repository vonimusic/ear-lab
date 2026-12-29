# Ear Lab

**English** · [Português](README.pt-BR.md)

**Daily ear training for DJs and producers.** Twenty-five minutes a day across pitch, harmony, the frequency spectrum, mix decisions and **harmonic mixing on the Camelot wheel**, with new questions every morning, five adaptive levels per skill, and a short visual lesson before every block.

**Try it:** https://ear-lab.ear-lab.workers.dev/ — installs as an app on phone and desktop and works offline.

Most ear trainers stop at intervals and chords, written for classical and conservatory students. DJs need more than that: hearing whether two tracks will clash before the blend, knowing which Camelot move lifts the energy and which one rubs, telling a boost at 250 Hz from one at 500 Hz in a club mix. Ear Lab trains those alongside the theory, in the same daily session.

## What a session trains

| Block | Minutes | What you learn to hear |
|---|---|---|
| Scale degrees | 4 | A note's job in the key after a I–IV–V–I cadence: 1-3-5, then pentatonic, the full scale, borrowed and chromatic notes |
| Intervals | 4 | From M3 / P5 / octave up to all 12, falling, harmonic and compound |
| Chord quality | 4 | Major/minor up to 13ths and altered dominants, in inversions, open voicings and four timbres |
| Frequency bands | 6 | Pick the boosted or cut octave on an **interactive EQ graph**, from 3 bands at +15 dB to 10 bands at ±6 dB |
| Harmonic mixing | 3 | **Camelot moves** between two loops: same key, ±1, relative (A↔B), diagonal, +2 / +7 energy boosts, and clashes |
| Studio drill | 4 | Rotates by weekday: level matching (to 0.5 dB), stereo position, compression, saturation, fine tuning (to 5 cents), reverb decay, and a Sunday mix-up |

Every sound is synthesized in the browser with the Web Audio API: chord voicings, a 120 bpm groove, a keys bed, Camelot loops with five different arrangement ideas, convolution reverbs and a compressor. Questions are generated from the date, so everyone gets a fresh set each day and nothing needs to be downloaded.

## How it teaches

- **A visual lesson before every block.** Three or four short steps teach what the level is about, each with a sound and a picture that moves with it, followed by every answer option as a playable example (new options are marked). Once you have seen a level's lesson, the block opens with a one-screen recap instead.
- **Feedback that explains.** A wrong scale degree shows both notes, the interval between them and where each wants to resolve, with "correct over the I chord" and "yours over the I chord" buttons. A wrong chord shows both spellings, the voicing, and exactly which chord tone differs. A wrong Camelot answer shows both keys' scales, how many notes they share, and why the move blends or clashes.
- **Review lesson when you miss the mark.** A block below the level-up score ends with your top mix-ups side by side, each playable on its own or back to back.
- **Adaptive levels.** Levels 1–2 move up at 75%; from level 3, at 80% (10 of 12, 8 of 10). The steps between levels follow the pedagogy research in `docs/pedagogy/`: one or two new things per level. Under 50% (40% on level 2) steps back a level.
- **Progress.** A streak, an 8-week practice calendar, levels and 14-day accuracy per skill, and your most common mix-ups per day.

## Run it locally

No build step and no dependencies. Serve the `app/` folder over HTTP:

```powershell
cd app
py -m http.server 8765 --bind 127.0.0.1
```

Open http://127.0.0.1:8765/. Or open `ear_lab.html` directly: it's the same app as a single file.

## Project layout

```
ear_lab.html       the whole app as one self-contained page (source of truth)
build_app.py       turns ear_lab.html into the installable app in app/
app/               the PWA: index.html (generated), manifest, service worker, icons, self-hosted fonts
wrangler.jsonc     Cloudflare static hosting for app/
DEVELOPING.md      run, build, deploy and ship-an-update steps
CLAUDE.md          how the project is developed with Claude Code (overseer + specialist agents)
.claude/agents/    the designer, pedagogy and sample-curator agents
brand/             VONI logo reference files (not MIT, all rights reserved; see brand/LICENSE.md)
docs/design/       design direction (DESIGN.md), the welcome prototype and screenshots
```

## Roadmap

- Real-world source material alongside the synthesis (vocals, full mixes, DJ-style loops), selected and cleared for licensing.
- Harmonic mixing with full tracks: blend two real mixes and judge the key move by ear.
- Beatmatching and phrasing drills (tempo drift, phrase boundaries, cue points).
- Cross-device progress sync in the installed app.
- Store builds (Android, Windows, iOS) from the same code.

## How it's built

Ear Lab is developed with [Claude Code](https://claude.com/claude-code). The main session acts as the overseer and works with three specialist agents defined in `.claude/agents/`: a **designer** (UI, layout and accessibility), a **pedagogy reviewer** (keeps lessons and feedback clear, accurate and well-paced) and a **sample curator** (finds and clears real audio for future drills). See `CLAUDE.md`.

## License

Code: [MIT](LICENSE). The font in `app/fonts/` (Sora) is under the SIL Open Font License 1.1; see `app/fonts/OFL.txt`. The VONI name and logo (`brand/`, and the copy drawn inline on the welcome screen) are trademarks, all rights reserved, and not covered by the MIT license; see `brand/LICENSE.md`.
