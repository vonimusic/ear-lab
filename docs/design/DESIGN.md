# Ear Lab design direction: the booth

Status: approved by the owner and built into `ear_lab.html` on 2026-12-04 (screenshots `screens/build-*`).
Owner's answers to §11: green/red kept for right/wrong (with ✓/✗ and text); Sora only; no photo; VONI logo in the welcome
footer only; always opens dark, the sun button switches to light (remembered per device); Start opens block 1 (its lesson
first at a new level); the progress line depends on account sync.
Prototype: `prototype-welcome.html` (welcome + home/plan). Screenshots: `screens/`.

## 1. Direction in one paragraph

Ear Lab becomes a dark DJ console. The page is the room (VONI black), every panel is the console housing
(VONI night blue), and only things that are live give off light: the one orange action pad, the cream readouts and
meters, the playing segment on the Camelot wheel. That rule comes straight from VONI's photography, where the light
always comes from the scene (booth LEDs, a red wash, a lamp) and everything else falls into shadow. The session becomes
six channel strips on a mixer, levels become LED meters, counters become CDJ-style displays, and the Camelot wheel,
drawn as a jog wheel, is the visual centrepiece. One typeface (Sora), the VONI palette, no photo treatments, no hype.

## 2. Brand reading: what I took from VONI's material, and why

Sources read: `VONI_BRANDING/CLAUDE.md` (rules), `00_marca/LEIA-ME.md`, `ASSETS.md`, both logo SVGs, the
`VONI_moodboard_visualizers_2026-10-30_v01` contact sheets (demos p01–p11, Guilherme Santos stage set, real-photo
picks, video frames) and the owner's font folder (Sora + OFL).

| In the brand | What it becomes in Ear Lab |
|---|---|
| Night/club photography: deep shadows, light that comes from the scene, motion blur | Dark-first UI where light means "live". Panels are unlit; only the current action, the playing sound and the readouts glow. No decorative gradients. |
| Palette: laranja `#D96E01`, preto `#0A0A0B`, azul-noite `#0D1726`, creme `#FFEBAF`, cinza `#8C9099`, branco | The whole token set is built from these six and mixes of them (§3). Orange = the one action / now playing. Cream = readouts, meters, the wordmark. Night blue = housing. |
| "Fonte única: Sora", no support family | Sora for everything, including data (Sora has `tnum`, so readouts stay aligned). Archivo, IBM Plex Sans and IBM Plex Mono are retired. |
| Logo in cream on dark, black on light only; never recoloured, rotated, outlined or shadowed | Used once, small, in the welcome footer ("Made by VONI"), cream in dark mode and black in light mode. Never in the app chrome, never as the app icon. |
| Voice: lowercase, fragmentary, suggests more than it explains | Kept for the wordmark only (`ear lab`, lowercase, with a power-LED dot). App copy stays plain and specific because it teaches and must make the case to reviewers (and the pedagogy reviewer's style rules apply). |
| "No influencer headlines", no palette duotones on photos | Headline is a plain description of the product, not a hook. No photos are recoloured. The prototype uses no photos at all (see open question 3). |
| Orgonite pyramid as the brand object | A quiet nod only: the play triangle is the one recurring glyph (on every play pad and the wheel hub). No literal pyramid illustration. |
| Booth photos (CDJs, mixer, hands on EQ knobs) in the Guilherme Santos set | The component vocabulary: channel strips with numbered CH labels, fader caps, LED level ladders, LCD readouts, jog-wheel strobe dots and the position marker. Kept flat and quiet so it reads as a tool, not a skeuomorphic toy. |

## 3. Palette tokens

Same token names as today (so the components keep working), plus four new ones: `--recess`, `--edge`,
`--cream`, `--accent-text`, `--focus`. Dark is the default; light is opt-in through the theme button and remembered
(`data-theme`). All values are palette colours or mixes of palette colours, except good/bad (see the exception below).

| Token | Dark (default) | Light | Use | Contrast check |
|---|---|---|---|---|
| `--bg` | `#0A0A0B` preto | `#FFF9E7` creme 30% + branco | page | |
| `--panel` | `#0D1726` azul-noite | `#FFFFFF` | console housing, cards | |
| `--panel-2` | `#1C2634` night + 12% cinza | `#FFF5D7` | raised controls, strips, pads | |
| `--recess` | `#0A0A0B` | `#0D1726` | sunk displays (LCD readouts, wheel hub, step numbers) | cream on it 15–17:1 |
| `--line` | `#29323F` | `#E7DFC6` | decorative rules only | (non-text) |
| `--edge` | `#666C77` | `#8A8C90` | outlines of controls that have no fill | 3.3:1 on panel (WCAG 1.4.11) |
| `--ink` | `#FFF5D7` creme 50% + branco | `#0A0A0B` | body text | 16.5:1 / 18.5:1 |
| `--ink-2` | `#8C9099` cinza | `#585A60` cinza 60% + preto | secondary text | 5.6:1 on panel, 4.8:1 on panel-2 / 6.5:1 |
| `--cream` | `#FFEBAF` | `#FFEBAF` (inside recess only) | wordmark, readouts | 16.7:1 on black |
| `--accent` | `#D96E01` laranja | `#D96E01` | primary pad fill, playing state, focus ring on pads | |
| `--accent-ink` | `#0A0A0B` | `#0A0A0B` | text on orange | 5.8:1 |
| `--accent-text` | `#D96E01` | `#9B5004` laranja 70% + preto | orange used as text | 5.3–5.8:1 / 5.6–5.9:1 |
| `--accent-soft` | `#3A2A1E` night + 22% laranja | `#FBE3C7` | "from" state, selected background | |
| `--meter` | `#FFEBAF` | `#0D1726` | lit LEDs, fader fill, heat cells | |
| `--meter-off` | `#1C2634` | `#E7E8E9` | unlit LEDs | |
| `--good` / `--good-bg` | `#4CC38A` / `#15302A` | `#1D7F53` / `#E1F3EA` | right answer | 8.1:1 / 5.0:1 |
| `--bad` / `--bad-bg` | `#F2766C` / `#3A1F20` | `#BF3B33` / `#FAE6E4` | wrong answer | 6.5:1 / 5.4:1 |
| `--focus` | `#FFEBAF` | `#0A0A0B` | 2 px focus ring, 3 px offset | |

Rules:
- **Orange as small text only on `--bg` or `--panel`.** On `--panel-2` it measures 4.49:1, just under AA; use
  `--ink` there and let orange carry only fills, outlines and large text.
- **The good/bad exception.** The VONI palette has no green and no red, and the brand rule says not to add colours.
  Answer feedback needs a right/wrong signal that is not orange (orange already means "act here") and that people
  already read without thinking, the same way a mixer's meter goes green to red. I kept the current green and red,
  used only for answer state and always paired with text ("Correct." / "Not quite.") and shape (solid vs dashed curve
  on the EQ graph), so colour is never the only cue. See open question 1.
- Glow: dark mode only, `0 0 22px -4px` orange at 55%, on the primary pad and the "next" LED. Nothing else glows.

## 4. Type

**One family: Sora** (variable, weight 100–800), SIL Open Font License 1.1, Copyright 2019 The Sora Project Authors.
OFL allows bundling and redistribution inside an MIT repo as long as the font is not sold on its own and keeps its
licence file. Ship it as `app/fonts/sora-latin.woff2` (subset of the variable TTF in the owner's font folder, about 30–40 KB)
next to the existing `OFL.txt`, with the Sora copyright line added. Remove the Archivo and IBM Plex files and update the
README licence line.

Glyph gap: Sora has no ♯ (U+266F), ♭ (U+266D), → (U+2192) or ↔ (U+2194), which the app uses everywhere (note names,
Camelot moves). Today's fonts don't have them either, so the system fallback already draws them and looks fine in the
screenshots. If the owner wants them matched, add a tiny OFL symbols subset (four glyphs) with a `unicode-range`
`@font-face` under the same family name.

Scale (phone → desktop; Sora, `font-feature-settings:"tnum"` on for all numbers):

| Role | Size / line | Weight | Notes |
|---|---|---|---|
| Display (welcome h1) | `clamp(36px, 9.6vw, 64px)` / 1.02 | 700 | tracking −0.035em |
| Screen title (h1 on plan) | `clamp(28px, 7.4vw, 40px)` / 1.05 | 600 | |
| Section (h2) | `clamp(24px, 6.4vw, 32px)` / 1.12 | 600 | |
| Card title (h3) | 17–18 / 1.3 | 600 | |
| Body | 16 / 1.55 (lede 17) | 400 | 16 minimum on phone, so iOS never zooms |
| Small | 13.5–14.5 / 1.45 | 400 | descriptions, notes |
| Label | 12 / 1.2, uppercase, +0.12em | 600 | replaces the old mono eyebrow |
| Readout | 22–26 / 1.1 | 600 | LCDs, scores, minutes |
| Big result | 64–80 / 1 | 700 | result score |

## 5. Layout system

- Spacing on a 4 px grid: 4, 8, 12, 16, 24, 32, 48, 64. Radii: 14 panels, 10 pads/strips, 22 the deck, 999 chips.
- **Phone (375 first):** single column, 16 px side padding (plus safe-area insets), panels full width, every primary
  pad full width at 56 px tall, a sticky bottom start bar on the welcome screen that appears once the hero button
  has scrolled away (hidden again when the closing button is on screen).
- **≥ 600 px:** primary pads return to their natural width.
- **≥ 960 px (desktop):** max width 1180. Welcome hero becomes two columns (text, then the 460 px deck). The plan keeps
  today's console split: main panel + 340 px rack. Channel strips turn from horizontal rows into vertical strips side
  by side (§6.1).
- No sideways scroll at any width (checked at 375 and 1440: `scrollWidth == clientWidth`).

## 6. Components

### 6.1 Channel strip (session block)
The session strip becomes a mixer. Each block is a strip with: `CH 01` label, a status LED (off = not started,
green = done, orange with glow = next up), the block name and one-line description, then the control area:
- welcome: a fader whose fill shows the block's minutes (out of 6) with a readout (`4 min`), and a "Master 25:00" row;
- plan: the score (`11/12`, `Next`, `Start`) and a 5-LED level meter.
On phone the strip is a row (CH column · text · control column). At ≥ 960 px it stands up: fader vertical, readout
at the bottom, like a real channel. The whole strip is one button on the plan screen (≥ 44 px, focus ring), with an
`aria-label` that reads out block, name, level, minutes and state.

### 6.2 Meters
- **Level meter:** 5 square LEDs (9 px, 3 px gap), lit in `--meter`, `role="img"` + "Level 2 of 5". Replaces `.pips`.
- **Session bar:** 25 one-minute segments across the plan panel; lit segments = minutes done today. Replaces `.minbar`.
- **Heat map:** same 8-week grid, cells lit in cream at three intensities, today ringed in orange.
- **LCD readout:** recessed black (night blue in light mode) box, cream tabular digits, small uppercase caption.
  Used for streak, minutes today, block timer, and the result score.

### 6.3 Camelot wheel (the centrepiece)
Drawn in SVG from data, clock layout (12 at the top, 1 at one o'clock): outer ring B (major), inner ring A (minor),
code over key name in each segment. Around it, a jog-wheel strobe ring (72 dots, every sixth larger) and an orange
position marker at 12 o'clock. The hub is a recessed platter that holds a play pad.
- **States:** "from" segment = `--accent-soft` fill + orange outline; "to" segment = solid orange with black text; an
  orange arc inside the ring shows the move.
- **Motion:** while a sound plays, only the strobe ring rotates (1.8 s per turn); labels never move. Off with
  reduced motion.
- **Monochrome on purpose.** The usual 12-hue Camelot rainbow would break the palette and compete with the answer
  colours; DJs recognise the wheel from its layout and codes, not its hues.
- **Where it appears:** welcome hero (with a playable 8A → 9A demo), the plan rack (reference wheel; replaces the
  12-row table), the harmonic-mixing drill (the two loops' keys highlighted after an answer) and its lesson.

### 6.4 EQ graph
Keep the current geometry and interaction (log axis 20 Hz–20 kHz, ±15 dB, one column per band, top/bottom halves for
boost/cut). Restyle only: graph background `--recess` like an analyser screen, grid lines `--line`, the 0 dB line and
frequency labels `--ink-2`, band nodes as cream fader caps, hover curve cream, chosen/right curves in good/bad (solid
vs dashed stays). Band numbers 1–9 above the columns stay as keyboard hints. Frequency labels use Sora `tnum`.

Phone drawing (2026-12-28, stage under 520 px): edge to edge in the panel, 1 unit = 1 px, 200 px tall plot, a shaded lane per
band. With 8+ bands the axis runs half an octave past the outer bands, so each lane is one octave wide (30-37 px at 375 px),
and labels alternate between two rows inside their lanes. Each touch area is at least 100 px tall and includes the label.
Touch preview lives inside the tap: the pressed band shows its curve and name, sliding changes band, lifting answers.

### 6.5 Buttons and pads
- **Primary pad:** orange fill, black text, 44 px (56 px for the one main action per screen), 10 px radius, a 1 px top
  highlight, glow in dark. One per screen.
- **Play pad (sound buttons):** night-blue pad with a cream play triangle; the first sound of a question is the orange
  one; while playing it shows a thin orange ring. Replaces the pill outline buttons.
- **Answer pads (choices):** `--panel-2` square-ish pads (min 56 px tall on phone, 2 or 3 per row), number hint top left,
  `--edge` outline, right/wrong fill with the good/bad backgrounds plus a ✓ / ✗ glyph.
- **Ghost / link:** outline in `--edge`, or underlined text link, for secondary actions.
- **Segmented control** (EQ source): `--edge` outline, selected segment has `--panel-2` fill and an orange underline.
- **Focus:** 2 px `--focus` ring, 3 px offset, on everything focusable (SVG EQ bands included).

### 6.6 Side rack
Four fold-down sections (`details.rack`). All open on the plan. In a drill or lesson only one is open: the band map (names only)
for Frequency bands, the wheel with Loop A's key marked for Harmonic mixing, the level meters for the rest (`syncChrome`).

### 6.7 App icon and share image
Sources in `icons/` (SVG) and `og.html`; `py docs/design/icons/build_icons.py` renders them into `app/icons/` and `app/og.png`.

## 7. Motion

Short and functional: 120 ms for press/hover, 200 ms for the sticky bar, LED/meter changes instant. The only loop is the
strobe ring while audio plays. No entrance animations, no parallax. `prefers-reduced-motion: reduce` turns off all
transitions and the strobe rotation (already in the prototype).

## 8. Screen by screen

### Welcome (new; first visit only)
Shown when there is no saved progress (`localStorage` empty) and reachable later from an "About" link in the top bar.
Flow, phone order:
1. Top bar: `ear lab` wordmark with LED dot, theme button.
2. Label "Daily ear training · DJs and producers"; h1 "Ear training for the booth and the studio."
3. Lede: "Twenty-five minutes a day. Hear whether two tracks will clash before you blend them, name the band that was
   boosted, and tell a minor 7th from a dominant 7th by ear." Second line: new questions every morning, five levels
   per skill that follow your accuracy, a lesson before each new level.
4. **Start today's session** (the single primary action) + "25 min · six blocks · headphones recommended" + a quiet
   "See today's plan first" text link.
5. The Camelot deck: press the hub to hear A minor go to E minor (Web Audio, offline), caption explains the +1 move
   ("the two keys share six of their seven notes, so the blend sits").
6. "Six blocks, one pass, 25 minutes.": the six channel strips with their minutes, summing to 25:00.
7. "Listen, answer, level up.": three numbered steps (lesson before each level, feedback that explains, levels that
   follow you), then facts chips: new set every morning, all sound made in the browser, no sign-up, works offline.
8. Closing: "Put your headphones on." + the same start button.
9. Footer: VONI logo + "Made by VONI, DJ and producer." and the licence line.

Start goes straight into block 1's level-1 lesson in the real app (the prototype routes it to the plan, since the
lesson isn't prototyped) and marks the welcome as seen. Desktop puts the deck beside the hero text so the wheel is
visible at first glance.

### Home / plan (`renderPlan`) — what changes
- Header: wordmark replaces the big "Ear Lab" h1 + paragraph (that pitch moves to the welcome). Date as a label, "Today's
  session" as the title, streak and minutes as two LCD readouts.
- Blocks list → channel strips with status LEDs, LED level meters and score readouts; the next block is outlined in
  orange. Phone: rows; desktop: six vertical strips.
- Minute bar → 25-segment session bar. Title becomes state-based ("Two blocks down, four to go").
- Primary pad "Continue with …" full width on phone. EQ source segmented control restyled.
- Rack: Progress (LCDs, LED heat map, levels as LED meters with accuracy), Camelot wheel (SVG, replaces the table),
  Frequency map (orange Hz column, unchanged content), "How it adapts" note unchanged.

### Drill (`renderDrill`)
- Header row: block name, level as an LED meter, and one LCD strip with `Q 4/12 · Score 3 · 1:42 / 4:00`.
- Sound buttons → play pads; while a sound plays its pad rings orange and, on harmonic mixing, the wheel strobe turns.
- Choices → answer pads (bigger on phone: 2 per row for long labels, 3 for short). Nothing moves under the pointer.
- Feedback panel: good/bad background + ✓/✗ + text; the review `dl` and "hear correct / hear yours" pads unchanged in
  content. Harmonic mixing adds the small wheel with both keys marked after an answer.
- Keyboard hints line stays (desktop only; hidden under 600 px where there is no keyboard).

### Lesson (`renderLesson`)
> **Since 2026-12-29** a lesson opens before every block: goal, then three or four steps (`AULA`), one at a time, under a
> picture that follows the audio clock (`FIG`, 340 x 190), then the example pads. A level already seen gets a one-screen
> recap. `FIG` timings mirror each item's `play()` in `LES`: change both together. The notes below describe the first version.

- Label "Lesson · Chord quality · level 3 of 5", title, `about` paragraph at 17 px, the "This level" focus as a
  cream-edged recessed panel (reads like a display note), example items as play pads in a 1-column (phone) /
  3-column grid, "New" tag in orange outline. One primary pad at the end. Copy unchanged (pedagogy reviewer owns it).

### Results (`renderResult`)
- Score in a large LCD (`11/12`, 92%), level change as an LED meter animating one step (instant with reduced motion)
  plus the existing sentence. Breakdown chips keep good/bad backgrounds. Review lesson cards become `--panel-2` strips
  with play pads. "Next: Intervals" is the primary pad.

### Progress (`renderProgress`)
- As in the plan rack above. On phone the rack stacks under the main panel (today's behaviour), Progress first.

## 9. Assets and licences

| Asset | Licence | Where it would live |
|---|---|---|
| Sora (variable, subset to woff2) | SIL OFL 1.1, © 2019 The Sora Project Authors | `app/fonts/`, with `OFL.txt` (MIT repo, fine) |
| Archivo, IBM Plex Sans/Mono | SIL OFL 1.1 | removed if this direction is approved |
| VONI logo (`VONI_logo_creme.svg`, `VONI_logo_preto.svg`) | Trademark, all rights reserved | a separate folder, e.g. `brand/` with a `LICENSE` that says "not MIT, all rights reserved", excluded from the MIT grant in the README. The prototype links it by relative path from `VONI_BRANDING` and does not copy it. |
| VONI photos (Bruno Cavalcanti, @fercoutinho, Guilherme Santos) | Photographers' copyright; credit mandatory | Not used. If ever used: same non-MIT folder, credit on screen, and written permission for redistribution in a public repo. |
| Icons (play triangle, sun) | drawn inline in SVG for this project | MIT with the code |

## 10. Accessibility checklist (carried over, verified in the prototype)

- Contrast AA for all text tokens (§3); control outlines 3:1 via `--edge`.
- Focus visible on every control (2 px ring, 3 px offset; orange ring on the round hub).
- Touch targets ≥ 44 px (pads, strips, theme button, links); answer pads ≥ 56 px tall on phone.
- Reduced motion respected. Live regions: the deck caption is `aria-live="polite"`; `#stage` stays `aria-live`.
- LED meters and the wheel have text equivalents (`role="img"` + `aria-label`); the decorative hero wheel is
  `aria-hidden` and its hub button is described by the caption.
- No sideways scroll at 375 px.

## 11. Open questions for the owner

1. **Green/red for right/wrong.** Keep them as the one exception to the six-colour palette (my recommendation), or go
   palette-pure (right = cream + ✓, wrong = cinza + ✗)?
2. **Sora only.** The brand says one family. That retires IBM Plex Mono, so numbers rely on Sora's tabular figures
   (they look good in the prototype). OK to drop the mono entirely?
3. **Photography.** The prototype uses none. One night-booth photo (e.g. Guilherme Santos's blue booth frame) behind
   the welcome hero would be very on-brand, but it needs the photographer's written permission for a public repo,
   adds ~100 KB offline, and must carry the credit. Worth asking?
4. **How visible should VONI be?** Now: footer logo + "Made by VONI" on the welcome only. More (logo in the top bar)
   or less (text only, no logo, so the repo needs no non-MIT folder)?
5. **Light theme.** Dark is default regardless of the system setting (booth first), light is opt-in. Or follow the
   system setting like today?
6. **Welcome → start.** Straight into block 1's lesson (proposed) or to the plan first?
7. **Copy.** The welcome text needs a pass by the pedagogy reviewer; "No sign-up, progress stays on this device"
   assumes the web build (the artifact build can sync to an account), so the wording may need a variant there.
