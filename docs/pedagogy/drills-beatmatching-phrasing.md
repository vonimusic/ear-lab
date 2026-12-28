# Two booth drills: beatmatching and phrasing

Specification for the next two Ear Lab drills. Status: designed, not coded, and **not yet heard by anyone**. The
millisecond figures are calculated; the gains and filter values are starting points to check by ear (section 6).

| | Beatmatching | Phrasing |
|---|---|---|
| Module id | `beat` | `phrase` |
| The learner judges | Which way Loop B is off the kick, and whether the gap grows | How many bars are left before the next change |
| Block | 10 questions, 4 min | 10 questions, 4 min |

In this document "gap" means the time between a Loop A kick and the Loop B tick that belongs to it.

## 1. What the research says

### How beatmatching by ear is taught

The guides agree on this order [1, 2]: pick two simple tracks, start both on a phrase, choose **one short sound** to
follow, listen to which way it slides, correct, start again. Digital DJ Tips adds two rules used here: a sound
that falls further and further behind means the track is slower, and you nudge first and fix the pitch second [1].

Beginner mistakes named in the guides: following the whole track instead of one sound, headphones too loud,
busy tracks, sections too short to hear the drift [1, 2]. The confusion between a **bad start** (nudge it) and a
**wrong tempo** (move the pitch fader) is my addition. It follows from "nudge first, then pitch", but no guide I
read lists it as a mistake.

One guide contradicts common hardware: Home DJ Studio says to move the slider up to speed up [2]. On most club
decks (Technics, Pioneer CDJ) down is faster. That is my knowledge, not from an opened source. The copy
therefore says "toward +" and "toward −", never "up" or "down".

### How phrasing is taught

Order [3]: beats and bars, find beat 1, count bars, recognise the cues of a change, line up two tracks, then odd
structures. The usual cues are a new drum layer, bass entering or leaving, a crash or a fill [3, 4].

Sources disagree on phrase length: DJ TechTools uses 8 bars (32 beats) [4], Wikipedia and Native Instruments say
8 to 16 [5, 6], Cursa says 8, 16 or 32 [3]. This drill uses **8 bars** throughout and says that longer phrases are
made of 8s. Mistakes named by Cursa: starting on the wrong beat, and assuming every track is regular [3].

### How small a difference people hear

| Finding | Number | Source |
|---|---|---|
| Tempo difference between two sequences heard one after the other | About 1.5% at best, for beats 300–800 ms apart; 2–3% is the figure usually quoted | Drake and Botte 1993 [8, 9]; quoted as 2–3% in [7] |
| Remembering and naming a tempo, 120–139 BPM | DJs 3.1% off on average, untrained listeners 7.9% | Foster et al. 2021 [7] (10 DJs, a pilot study) |
| One beat out of place in a steady sequence | About 2.5% of the beat, so about 12 ms at 120 BPM | Friberg and Sundberg 1995 [10] |
| Which of two sounds came first, lab tones | About 17–20 ms | Hirsh 1959, through later papers [11] |
| Whether bass or drums lead, real jazz duos | Barely above chance at 30 ms or less | Butterfield 2010, through [12] |
| Two very regular beats heard as one | Only "a very small" gap is allowed; no number given | Birmingham study 2014 [13] |

These disagree because the tasks differ. Two conclusions shape the drill:

1. **Tempo alone is not the cue.** A 1–2% difference is close to what people can just detect when they hear the
   loops one after the other. Played together, the same difference grows into a gap that is easy to hear. So the
   loops must overlap, and the solo buttons will not give the answer away.
2. **30 ms is my working floor** for telling which sound is first in music. This is a judgement between the 17–20 ms
   lab figure and the 30 ms jazz result. Every non-locked question passes it well before the clip ends.

## 2. Beatmatching drill (`beat`)

**Why it matters.** It trains you to hear which of two tracks is in front and whether the gap is growing. In the
booth that tells you what to touch: the pitch fader for a wrong tempo, the jog wheel for a bad start.

### 2.1 Question and answer rule

| Id | Answer | True when |
|---|---|---|
| `fast` | Faster | Loop B's tempo is higher, so its tick moves further in front of the kick |
| `slow` | Slower | Loop B's tempo is lower, so its tick falls further behind |
| `lock` | Locked | Same tempo, same start |
| `ahead` | Ahead | Same tempo, Loop B started early; the gap never changes |
| `behind` | Behind | Same tempo, Loop B started late; the gap never changes |

If the gap grows, the answer is Faster or Slower, even when Loop B was already off at the start (level 5). The gap
never shrinks or crosses the kick in this drill. Choices always appear in the table's order, so the keys stay
stable from level to level.

### 2.2 Sound

- **Loop A:** `assets.groove` at 120 BPM, gain 0.6. Play it as one looping buffer source, the way `eqPlay` does.
  Do not chain `playBuf` calls: its 10 ms fade-in would soften the first kick of every repeat. At levels 1–2 it
  runs through a lowpass at 1 kHz, which removes the hats and dulls the snare, so the kick is the clearest reference.
- **Loop B:** one tick per beat, bright and dry: `click(t, null, 0.45)` plus
  `note(m2f(p), t, 0.09, 0.22, null, "pluck")`. Pick `p` once per question from 76, 81, 84 (E, A, C, which fit both
  chords of the groove).
- **Schedule Loop B tick by tick. Never speed up a buffer to make it.** Changing `playbackRate` by 2% also raises
  the pitch by 34 cents, and the learner could answer by pitch.
- **The two loops must sound different.** With two identical kicks nobody can tell which one came first.
- **No panning.** Timbre separates the loops, so the drill also works in mono.

Timing, with `tA` = start + 0.1 s (room for an early tick), `d` the tempo difference as a fraction, `s0` the start
offset in seconds (negative = early):

- Kick `n` sounds at `tA + 0.5·n`.
- Tick `n` sounds at `tA + s0 + 0.5·n / (1 + d)`, with `d` positive for `fast`, negative for `slow`, 0 otherwise.
- Play exactly `4 × bars` ticks (`n` from 0). Stop Loop A at `tA + 2·bars`.

One function that plays bars `from` to `to` of a clip covers the question, the lesson and every replay. Loop A
then starts at buffer offset 0 s for an odd bar and 2 s for an even bar.

Buttons: **A + B** (first, so Space plays it), **Loop A**, **Loop B**, **Stop**. Loop A and Loop B play that loop
alone for the same length.

### 2.3 Levels

| Level | Answers | Tempo difference | Start offset | Bars (time) | Loop A | New at this level |
|---|---|---|---|---|---|---|
| 1 | fast, slow | ±2.0% (122.4 / 117.6 BPM) | 0 | 4 (8 s) | lowpass 1 kHz | The task itself |
| 2 | fast, slow | ±1.5% (121.8 / 118.2) | 0 | 4 (8 s) | lowpass 1 kHz | Smaller difference |
| 3 | + lock | ±1.0% (121.2 / 118.8) | 0 | 4 (8 s) | full groove | Locked; hats and bright snare |
| 4 | + ahead, behind | ±1.0% | tempo questions 0; ahead −60 ms, behind +60 ms | 4 (8 s) | full groove | Constant gaps |
| 5 | all five | ±0.4% (120.5 / 119.5) | fast and ahead −40 ms, slow and behind +40 ms | 8 (16 s) | full groove | Already off at bar 1; slow drift |

At every level pick the answer with equal odds. At level 5 give `lock` half the weight of the others, because it is
the easy one there. A negative offset is early. At level 5 the offset goes the same way as the
drift, so the gap only ever widens.

### 2.4 Difficulty check

Calculated with the timing rule above. "Last beat" is the final kick of the clip, half a second before its end.

| Level | Drift per bar | Gap at the last beat, fast / slow | Gap first reaches 30 ms | Share of a beat |
|---|---|---|---|---|
| 1 | 39 ms | 147 / 153 ms | beat 5 (2.0 s) | 0.31 |
| 2 | 30 ms | 111 / 114 ms | beat 6 (2.5 s) | 0.23 |
| 3 | 20 ms | 74 / 76 ms | beat 8 (3.5 s) | 0.15 |
| 4 | 20 ms | 74 / 76 ms (constant gaps: 60 ms) | beat 8 (3.5 s) | 0.15 |
| 5 | 8 ms | 102 / 102 ms, of which 62 is drift (constant gaps: 40 ms) | beat 1 | 0.20 |

The drift per bar falls at every step except 3 to 4, where the new answers are the difficulty.

- **Bigger is not easier.** At 4% over 4 bars the last gap would be 288 ms, more than half a beat (250 ms). A tick
  that far in front of one kick sounds like a tick behind the previous one, and the right answer sounds wrong.
  Keep the last gap under about 160 ms, and under 125 ms once the offbeat hats are audible (levels 3–5).
- **Level 5 is the one most likely to be too hard.** The gap grows from 40 to 102 ms in small steps of 8 ms a bar.
  If testers score under about 60%, use 0.5% (40 to 117 ms) before changing anything else.
- **Level 2 may be too close to level 1.** That is acceptable: levels 1–2 should build confidence.
- **Time.** Ten clips heard once take 80 s at levels 1–4 and 160 s at level 5, so level 5 runs past 4 minutes if the
  learner replays often. The timer does not cut the block off.
- **Guessing.** With two answers, 8 of 10 by pure guessing happens 5.5% of the time; with 8 questions the 75% mark
  would be reached 14.5% of the time. That is why this block has 10 questions.

### 2.5 Mix-ups

| Pair | How to tell them apart |
|---|---|
| Faster / Slower | Which sound comes first at the end: tick-kick is faster, kick-tick is slower |
| Ahead / Behind | The same order test, from the first beat |
| Faster / Ahead | Compare the first bar with the last. Wider at the end: faster. The same: ahead |
| Slower / Behind | The same comparison, with the tick after the kick |
| Slower or Faster / Locked | Wait for the last bar. A locked tick still sits inside the kick there |

### 2.6 Copy: drill

Portuguese note: **tempo** in Portuguese means "beat". For the speed, the copy uses **andamento**.

| String | English | Português |
|---|---|---|
| name | Beatmatching | Beatmatching |
| desc | Hear which way Loop B drifts from the kick | Ouça para que lado o Loop B sai do kick |
| welcome line | Hear which of two loops is in front, and why | Ouça qual de dois loops está na frente, e por quê |
| tip | Follow only the kick in Loop A and the tick in Loop B. Ask which one you hear first: tick before kick means Loop B is in front, kick before tick means it is behind. Then ask whether the gap grows. A growing gap is a tempo difference; a gap that stays the same is an early or late start. | Siga só o kick do Loop A e o clique do Loop B. Pergunte qual você ouve primeiro: clique antes do kick quer dizer que o Loop B está na frente, kick antes do clique quer dizer que ele está atrás. Depois pergunte se a distância cresce. Distância que cresce é diferença de andamento; distância que não muda é entrada adiantada ou atrasada. |
| prompt, levels 1–2 | Both loops start together. Is Loop B faster or slower than Loop A? | Os dois loops começam juntos. O Loop B está mais rápido ou mais lento que o Loop A? |
| prompt, level 3 | Both loops start together. Is Loop B faster, slower or locked to Loop A? | Os dois loops começam juntos. O Loop B está mais rápido, mais lento ou encaixado no Loop A? |
| prompt, level 4 | Loop B may have the wrong tempo or a bad start. Which is it? | O Loop B pode estar no andamento errado ou ter entrado fora da hora. Qual é o caso? |
| prompt, level 5 | Unless it is locked, Loop B is off from the first beat. Does the gap grow or stay the same? | Se não estiver encaixado, o Loop B já começa fora do kick. A distância cresce ou fica igual? |
| buttons | A + B · Loop A · Loop B · Stop | A + B · Loop A · Loop B · Parar |
| `fast` / sub | Faster / pulls away in front | Mais rápido / vai adiantando |
| `slow` / sub | Slower / falls further behind | Mais lento / vai atrasando |
| `lock` / sub | Locked / stays together | Encaixado / fica junto |
| `ahead` / sub | Ahead / early start, same tempo | Adiantado / entrou cedo, mesmo andamento |
| `behind` / sub | Behind / late start, same tempo | Atrasado / entrou tarde, mesmo andamento |

### 2.7 Copy: lesson

**about**

- EN: Two tracks are beatmatched when their kicks land together and stay together. Two things can go wrong: the
  tempo is different, so the gap grows, or the start was early or late, so the gap stays the same. Here Loop A is
  the groove and Loop B is a bright tick on every beat.
- PT: Duas faixas estão encaixadas quando os kicks caem juntos e continuam juntos. Duas coisas podem dar errado: o
  andamento é diferente, e a distância cresce, ou a entrada foi cedo ou tarde, e a distância não muda. Aqui o Loop A
  é o groove e o Loop B é um clique brilhante em cada tempo.

**lv** (one focus per level)

| Level | English | Português |
|---|---|---|
| 1 | Loop B runs 2% faster or slower than Loop A. Both start together, then the tick slides away from the kick. Wait for the last bar and say what you hear: "tick-kick" is faster, "kick-tick" is slower. | O Loop B está 2% mais rápido ou mais lento que o Loop A. Os dois começam juntos e o clique vai saindo do kick. Espere o último compasso e diga o que ouve: "clique-kick" é mais rápido, "kick-clique" é mais lento. |
| 2 | The same question at 1.5%, so the tick slides more slowly. The first bar sounds almost together. Hold your answer until the third bar, when the order is clear. | A mesma pergunta com 1,5%, então o clique sai mais devagar. O primeiro compasso soa quase junto. Segure a resposta até o terceiro compasso, quando a ordem fica clara. |
| 3 | Locked joins, the difference drops to 1%, and Loop A now plays with its hats and a bright snare. A locked tick sits inside the kick from the first beat to the last. If you are unsure, compare the last bar with the first: any gap at the end means the tempo is off. | Entra o Encaixado, a diferença cai para 1% e o Loop A agora toca com chimbal e caixa brilhante. Um clique encaixado fica dentro do kick do primeiro ao último tempo. Na dúvida, compare o último compasso com o primeiro: qualquer distância no fim quer dizer andamento diferente. |
| 4 | Ahead and Behind join: the tempo is right, but Loop B started 60 ms early or late. Listen to the first bar. A gap there that never changes is a bad start, which you fix with a nudge; a gap that begins at zero and grows is a tempo problem, which you fix with the pitch fader. | Entram Adiantado e Atrasado: o andamento está certo, mas o Loop B entrou 60 ms cedo ou tarde. Ouça o primeiro compasso. Uma distância que já está ali e não muda é entrada errada, e se corrige com um toque no jog; uma distância que começa em zero e cresce é andamento, e se corrige no pitch fader. |
| 5 | Every loop that isn't locked starts 40 ms off, so the first bar only tells you the side. Compare bars 1 and 8: a constant gap stays at 40 ms, a 0.4% tempo difference widens it to about 100 ms. | Todo loop que não está encaixado começa 40 ms fora, então o primeiro compasso só diz o lado. Compare os compassos 1 e 8: a distância constante continua em 40 ms, e uma diferença de 0,4% no andamento a abre para cerca de 100 ms. |

**items** (ids equal the answer ids, so the review lesson can pair them). Play the level's own clip. At level 5 play
bars 1–2, a 0.4 s pause, then bars 7–8, with the status showing "Bars 1–2" / "Compassos 1–2" and "Bars 7–8" /
"Compassos 7–8".

| Id | English | Português |
|---|---|---|
| `fast` | The tick arrives before the kick, a little earlier on every beat. | O clique chega antes do kick, um pouco mais cedo a cada tempo. |
| `slow` | The tick arrives after the kick, a little later on every beat. | O clique chega depois do kick, um pouco mais tarde a cada tempo. |
| `lock` | Tick and kick sound like one hit from start to end. | Clique e kick soam como um golpe só, do começo ao fim. |
| `ahead` | The tick comes just before the kick, by the same amount every time. | O clique vem logo antes do kick, sempre com a mesma distância. |
| `behind` | The tick comes just after the kick, by the same amount every time. | O clique vem logo depois do kick, sempre com a mesma distância. |

### 2.8 Copy: feedback

**Lines, in order.** Right answer: Answer, In the booth. Wrong answer: Answer, You chose, The difference, In the
booth. All are short, so no `FB_FIRST` entry is needed. Headings reuse `T_ANS`, `T_YOU`, `T_DIFF`; the new one is
"In the booth" / "Na cabine".

`{bpm}` is Loop B's tempo with one decimal, `{end}` the gap at the last beat and `{off}` the start offset, both in
whole ms. Use `nf()` for the decimal comma.

| Answer line | English | Português |
|---|---|---|
| `fast`, levels 1–4 | Faster. Loop B ran at {bpm} BPM against 120 and was {end} ms in front by the last beat. | Mais rápido. O Loop B estava a {bpm} BPM contra 120 e chegou ao último tempo {end} ms na frente. |
| `slow`, levels 1–4 | Slower. Loop B ran at {bpm} BPM against 120 and was {end} ms behind by the last beat. | Mais lento. O Loop B estava a {bpm} BPM contra 120 e chegou ao último tempo {end} ms atrás. |
| `fast`, level 5 | Faster. Loop B ran at {bpm} BPM against 120: the gap in front grew from {off} to {end} ms. | Mais rápido. O Loop B estava a {bpm} BPM contra 120: a distância na frente cresceu de {off} para {end} ms. |
| `slow`, level 5 | Slower. Loop B ran at {bpm} BPM against 120: the gap behind grew from {off} to {end} ms. | Mais lento. O Loop B estava a {bpm} BPM contra 120: a distância atrás cresceu de {off} para {end} ms. |
| `lock` | Locked. Same tempo, same start: tick and kick landed together on every beat. | Encaixado. Mesmo andamento, mesma entrada: clique e kick caíram juntos em todos os tempos. |
| `ahead` | Ahead. Same tempo, but Loop B started {off} ms early and stayed there. | Adiantado. Mesmo andamento, mas o Loop B entrou {off} ms cedo e ficou assim. |
| `behind` | Behind. Same tempo, but Loop B started {off} ms late and stayed there. | Atrasado. Mesmo andamento, mas o Loop B entrou {off} ms tarde e ficou assim. |

**You chose** uses the picked choice's label and its lesson item text: "Slower. The tick arrives after the kick, a
little later on every beat."

| In the booth | English | Português |
|---|---|---|
| `fast` | Move Loop B's pitch fader a little toward −, then hold the jog wheel back until the kicks meet. | Leve o pitch fader do Loop B um pouco para o − e segure o jog até os kicks se encontrarem. |
| `slow` | Move Loop B's pitch fader a little toward +, then push the jog wheel forward until the kicks meet. | Leve o pitch fader do Loop B um pouco para o + e empurre o jog para a frente até os kicks se encontrarem. |
| `lock` | Leave the pitch fader and the jog wheel alone. You can bring Loop B in. | Não mexa no pitch fader nem no jog. Pode abrir o Loop B. |
| `ahead` | Leave the pitch fader where it is. Hold the jog wheel back for a moment. | Deixe o pitch fader onde está. Segure o jog por um instante. |
| `behind` | Leave the pitch fader where it is. Push the jog wheel forward for a moment. | Deixe o pitch fader onde está. Empurre o jog para a frente por um instante. |

**The difference.** One text per pair, whichever of the two was right.

| Pair | English | Português |
|---|---|---|
| fast + slow | The order is reversed. Faster ends as tick-kick, slower ends as kick-tick. | A ordem é a contrária. Mais rápido termina em clique-kick, mais lento termina em kick-clique. |
| ahead + behind | The order is reversed. Ahead is tick-kick, behind is kick-tick. | A ordem é a contrária. Adiantado é clique-kick, atrasado é kick-clique. |
| fast + ahead | In both, the tick comes first. When Loop B is faster the gap widens; when it is only ahead the gap stays the same. | Nos dois o clique vem primeiro. Se o Loop B está mais rápido, a distância aumenta; se só está adiantado, ela não muda. |
| slow + behind | In both, the kick comes first. When Loop B is slower the gap widens; when it is only behind the gap stays the same. | Nos dois o kick vem primeiro. Se o Loop B está mais lento, a distância aumenta; se só está atrasado, ela não muda. |
| fast + lock | Listen to the last bar. A locked tick is still inside the kick; a faster one has moved in front of it. | Ouça o último compasso. O clique encaixado continua dentro do kick; o mais rápido já passou para a frente. |
| slow + lock | Listen to the last bar. A locked tick is still inside the kick; a slower one has dropped behind it. | Ouça o último compasso. O clique encaixado continua dentro do kick; o mais lento já ficou para trás. |
| ahead + lock | Listen for one hit or two. Locked is a single hit; ahead is a quick tick-kick on every beat. | Ouça se é um golpe ou dois. Encaixado é um golpe só; adiantado é um clique-kick rápido em cada tempo. |
| behind + lock | Listen for one hit or two. Locked is a single hit; behind is a quick kick-tick on every beat. | Ouça se é um golpe ou dois. Encaixado é um golpe só; atrasado é um kick-clique rápido em cada tempo. |
| fast + behind | Two things differ. Faster is tick-kick with a widening gap; behind is kick-tick with a gap that stays the same. | Duas coisas mudam. Mais rápido é clique-kick com a distância aumentando; atrasado é kick-clique com a distância igual. |
| slow + ahead | Two things differ. Slower is kick-tick with a widening gap; ahead is tick-kick with a gap that stays the same. | Duas coisas mudam. Mais lento é kick-clique com a distância aumentando; adiantado é clique-kick com a distância igual. |

**Replay buttons**

| Button | Português | When | Plays |
|---|---|---|---|
| First bar, last bar | Primeiro e último compasso | always | Bar 1, 0.4 s of silence, then the last bar. Status: "First bar" / "Primeiro compasso", "Last bar" / "Último compasso" |
| Correct → yours (`T_CY`) | Certa → a sua | wrong only | The last two bars of the right clip, 0.4 s, then the last two bars of the picked answer's clip. If the pair is fast + ahead or slow + behind, play first bar and last bar of each instead |
| Yours (`T_YOURS`) | A sua | wrong only | The picked answer's full clip at this level's numbers |

## 3. Phrasing drill (`phrase`)

**Why it matters.** It trains you to count bars from a change and know when the next one is coming. In the booth
that count is the time you have left to bring the next track in on the phrase.

### 3.1 Question and answer rule

The learner hears a track that changes every 8 bars. The music stops exactly at the end of a bar, and they say how
many bars are left before the next change.

- `k` = full bars heard since the last real change. **Answer = 8 − k.** Choice ids are `"1"` to `"7"`.
- From level 3 the clip starts `pre` bars before a change, so the count must restart at that change.

Two other formats were considered. "Did Loop B land on the phrase?" needs two full tracks and about 30 seconds per
question, and has only two answers. "Which bar does the phrase start on?" trains the change but not the count. This
format trains both, and the feedback plays the learner's answer as a mix-in, landing on the phrase or off it.

### 3.2 Sound

120 BPM, 2 s per bar, bars of a phrase numbered 1 to 8.

- **Groove:** `assets.groove`, gain 0.6, one looping source through a highpass filter (20 Hz = open). It alternates
  Am7 on odd bars and Fmaj7 on even bars, so start it at buffer offset 0 s for an odd bar and 2 s for an even bar.
  This alternation is a counting aid the lesson teaches.
- **Arp layer:** eight eighth-notes per bar, `note(m2f(m), t, 0.22, 0.10, null, "pluck")`. Odd bars use MIDI
  69 72 76 79, even bars 69 72 76 77, in the order 0 1 2 3 2 1 2 3.
- **Crash:** `playBuf(irBuf(1.5), t, 0, 1.5, 0.6)` plus `click(t, null, 0.5)`. Call `irBuf(1.5)` in `startBlock`, before
  the first question.
- **Fill:** four clicks on the sixteenths of beat 4, at volumes 0.25, 0.35, 0.45, 0.55.
- **Stop:** fade everything over the last 20 ms before the barline.

Changes:

| Id | Before the change | From the change on |
|---|---|---|
| `arpIn` | groove | groove + arp |
| `arpOut` | groove + arp | groove |
| `bassIn` | groove, highpass 400 Hz | groove, filter open |
| `bassOut` | groove, filter open | groove, highpass 400 Hz |

Buttons: **Play** (first), **One bar**, **Stop**. "One bar" plays one bar of plain groove with the status counting
"1", "2", "3", "4", to show how long a bar is.

### 3.3 Levels

| Level | Clip | Bars heard after the change (`k`) | Bars before it (`pre`) | Change | Choices | New at this level |
|---|---|---|---|---|---|---|
| 1 | From bar 1 | 2, 4, 6 | 0 | crash + arp at bar 1 | 2, 4, 6 | The task itself |
| 2 | From bar 1 | 2 to 7 | 0 | crash + arp at bar 1 | 1–6 | Odd numbers of bars |
| 3 | Starts mid-phrase | 2 to 7 | 1, 2, 3 | `arpIn` with crash | 1–6 | You must find the change |
| 4 | Starts mid-phrase | 2 to 7 | 1, 2, 3 | any of the four, no crash | 1–6 | A layer is the only cue |
| 5 | Starts mid-phrase | 2 to 7 | 1, 2 | any of the four; half have a fill and crash | 1–7 | A fill that changes nothing |

At level 5, whenever `k` is 5 or more, a fill on beat 4 of bar 4 leads to a crash on bar 5, and no layer changes. A
learner who restarts the count there answers `12 − k`, which is always 4 too many. Choice 7 exists so that this wrong
answer can be picked; it is never correct. Half of the real changes also get a fill and crash, so "a crash is always a
trick" is not a rule that works.

Pick `k` with equal odds. The bar-1 arp of levels 1–2 stays on for the whole clip.

### 3.4 Difficulty check

| Level | Clip length: shortest / average / longest | 10 clips, once each |
|---|---|---|
| 1 | 4 / 8 / 12 s | 80 s |
| 2 | 4 / 9 / 14 s | 90 s |
| 3 | 6 / 13 / 20 s | 130 s |
| 4 | 6 / 13 / 20 s | 130 s |
| 5 | 6 / 12 / 18 s | 120 s |

- **Level 1 will be trivially easy for a working DJ.** One block moves them up. Beginners need it, because the
  "is the bar I'm hearing bar 0 or bar 1" question has to be settled first.
- **Level 4 depends on the speakers.** A phone barely plays what `bassIn` and `bassOut` change. Its lesson asks for
  headphones.
- **Guessing** is not a problem: 8 of 10 by chance is 0.3% at level 1 and lower above.

### 3.5 Mix-ups

| Mistake | How the learner fixes it |
|---|---|
| One bar out | The bar that starts with the change is bar 1. Say "one" on it, not after it |
| Counting from the start of the clip | Drop the count and restart when a layer enters or leaves |
| Losing count halfway | Count in pairs: Am7 bars are odd, Fmaj7 bars are even |
| Taking a fill for a change | After a real change the music stays different. After a fill it goes back to what it was |

### 3.6 Copy: drill

| String | English | Português |
|---|---|---|
| name | Phrasing | Fraseado |
| desc | Count the bars left before the next change | Conte quantos compassos faltam para a próxima mudança |
| welcome line | Count the bars left before a track changes | Conte quantos compassos faltam para a faixa mudar |
| tip | Count bars, not beats: say "1, 2, 3, 4", then "2, 2, 3, 4", then "3, 2, 3, 4". The bar that starts with the change is bar 1. When the music stops, take the last bar number away from 8. The groove helps: the chord changes every bar, so the pattern repeats every two. | Conte compassos, não tempos: diga "1, 2, 3, 4", depois "2, 2, 3, 4", depois "3, 2, 3, 4". O compasso que começa com a mudança é o compasso 1. Quando a música parar, subtraia de 8 o número do último compasso. O groove ajuda: o acorde muda a cada compasso, então o padrão se repete de dois em dois. |
| prompt, levels 1–2 | An 8-bar phrase starts, then the music stops at the end of a bar. How many bars are left before the next change? | Uma frase de 8 compassos começa e a música para no fim de um compasso. Quantos compassos faltam para a próxima mudança? |
| prompt, levels 3–5 | You come in partway through a track. The change you hear starts a new 8-bar phrase. How many bars are left when the music stops? | Você pega a faixa no meio. A mudança que você ouve começa uma nova frase de 8 compassos. Quantos compassos faltam quando a música para? |
| buttons | Play · One bar · Stop | Tocar · Um compasso · Parar |
| choice sub, 1 | bar left | compasso |
| choice sub, 2–7 | bars left | compassos |

### 3.7 Copy: lesson

**about**

- EN: Most dance tracks change every 8 bars: a layer enters, the bass drops out, a crash lands. Those 8 bars are a
  phrase, and 16- and 32-bar sections are built from them. If you know where you are in the phrase, you know when to
  bring the next track in.
- PT: A maioria das faixas de pista muda a cada 8 compassos: uma camada entra, o baixo sai, cai um crash. Esses 8
  compassos são uma frase, e as seções de 16 e 32 compassos são feitas delas. Se você sabe em que ponto da frase
  está, sabe a hora de abrir a próxima faixa.

**lv**

| Level | English | Português |
|---|---|---|
| 1 | The clip starts with a crash on bar 1 and stops after 2, 4 or 6 bars. Count the crash bar as 1. If you heard 2 bars, 6 are left; 4 leaves 4; 6 leaves 2. | O trecho começa com um crash no compasso 1 e para depois de 2, 4 ou 6 compassos. Conte o compasso do crash como 1. Se você ouviu 2 compassos, faltam 6; 4 deixam 4; 6 deixam 2. |
| 2 | Now the clip can stop after any bar from 2 to 7. Listen to the chord: the first bar is Am7, the second Fmaj7, and they keep alternating. If the music stops after an Am7 bar, you heard an odd number of bars, so an odd number is left. | Agora o trecho pode parar depois de qualquer compasso, do 2 ao 7. Ouça o acorde: o primeiro compasso é Am7, o segundo é F7M, e eles continuam se alternando. Se a música parar depois de um compasso de Am7, você ouviu um número ímpar de compassos, então falta um número ímpar. |
| 3 | You now come in 1 to 3 bars before the change. Those bars belong to the old phrase, so don't count them. Wait for the crash and the new arpeggio, call that bar 1, and count from there. | Agora você entra de 1 a 3 compassos antes da mudança. Esses compassos são da frase anterior, então não conte. Espere o crash e o arpejo novo, chame esse compasso de 1 e conte a partir dali. |
| 4 | The crash is gone. The change is a layer: the arpeggio or the bass enters or leaves and stays that way. Use headphones, because small speakers hide the bass. | O crash sumiu. A mudança é uma camada: o arpejo ou o baixo entra ou sai e continua assim. Use fones, porque alto-falantes pequenos escondem o baixo. |
| 5 | Some clips have a drum fill and a crash in the middle of the phrase. Ask what is different afterwards. If a layer entered or left, it is a new phrase; if the music goes back to what it was, keep counting. | Alguns trechos têm uma virada de bateria e um crash no meio da frase. Pergunte o que ficou diferente depois. Se uma camada entrou ou saiu, é uma frase nova; se a música voltou ao que era, continue contando. |

**items.** One per choice, id = the answer, label "3 bars left" / "Faltam 3 compassos" (1: "1 bar left" / "Falta 1
compasso"). Each plays a phrase from bar 1 and stops after `8 − answer` bars, with the status counting "Bar 1", "Bar 2"
… / "Compasso 1", "Compasso 2" …. Item 7 plays one bar.

| Id | English | Português |
|---|---|---|
| 7 | 1 bar heard. The phrase has only just started. | 1 compasso ouvido. A frase acabou de começar. |
| 6 | 2 bars heard. The chord pair has played once. | 2 compassos ouvidos. O par de acordes tocou uma vez. |
| 5 | 3 bars heard. The chord pair has started again. | 3 compassos ouvidos. O par de acordes começou de novo. |
| 4 | 4 bars heard. You are exactly halfway. | 4 compassos ouvidos. Você está exatamente na metade. |
| 3 | 5 bars heard. You are one bar past halfway. | 5 compassos ouvidos. Você passou um compasso da metade. |
| 2 | 6 bars heard. One more chord pair and the change arrives. | 6 compassos ouvidos. Mais um par de acordes e a mudança chega. |
| 1 | 7 bars heard. The next bar is the last one before the change. | 7 compassos ouvidos. O próximo compasso é o último antes da mudança. |

Three extra items show the new idea of levels 3–5. Their ids are not answers, so the lesson page marks them "New" and
the review lesson ignores them.

| Id, level | Label EN / PT | English | Português | Plays |
|---|---|---|---|---|
| `mid`, 3 | Finding the change / Achar a mudança | Two bars of the old phrase, then the crash and the arpeggio start bar 1. | Dois compassos da frase anterior, depois o crash e o arpejo abrem o compasso 1. | 2 bars before, 2 after, `arpIn` with crash |
| `quiet`, 4 | A change with no crash / Mudança sem crash | The bass leaves and stays out. That bar is bar 1. | O baixo sai e continua fora. Esse compasso é o compasso 1. | 2 before, 2 after, `bassOut` |
| `fill`, 5 | A fill that changes nothing / Virada que não muda nada | The drums fill and a crash lands, then the same groove goes on. Keep counting: this is bar 5. | A bateria faz uma virada e cai um crash, depois o mesmo groove continua. Siga contando: este é o compasso 5. | Bars 3 to 6 with the fill |

Status for these: "Bar 7", "Bar 8", "Bar 1" and so on. `fill` first appears at level 5, `quiet` at 4, `mid` at 3; each
shows only at its own level.

### 3.8 Copy: feedback

**Lines, in order.** Right answer: Answer, The change (levels 3–5). Wrong answer: Answer, You chose, The difference, The
change (levels 3–5). New heading: "The change" / "A mudança". No `FB_FIRST` entry.

`{n}` = right answer, `{k}` = bars heard, `{p}` = the pick, `{x}` = the difference between them.

| Line | English | Português |
|---|---|---|
| Answer | {n} bars left. You heard {k} bars of the phrase, and 8 − {k} = {n}. | Faltam {n} compassos. Você ouviu {k} compassos da frase, e 8 − {k} = {n}. |
| Answer, n = 1 | 1 bar left. You heard 7 bars of the phrase, and 8 − 7 = 1. | Falta 1 compasso. Você ouviu 7 compassos da frase, e 8 − 7 = 1. |
| You chose, p > n | {p} bars left. You would have come in {x} bars after the change. | Faltam {p} compassos. Você teria entrado {x} compassos depois da mudança. |
| You chose, p < n | {p} bars left. You would have come in {x} bars before the change. | Faltam {p} compassos. Você teria entrado {x} compassos antes da mudança. |

Use the singular "bar" / "compasso" and "Falta" when a number is 1.

**The difference.** Use the first rule that matches.

| # | When | English | Português |
|---|---|---|---|
| 1 | Level 5, k ≥ 5, p = n + 4 | You restarted the count at the fill. The groove went back to what it was, so that crash was bar 5 of the same phrase. | Você recomeçou a conta na virada. O groove voltou ao que era, então aquele crash era o compasso 5 da mesma frase. |
| 2 | Levels 3–5, p = n − pre | Your answer fits a count from the start of the clip. Restart at the change: that bar is bar 1. | Sua resposta bate com uma conta desde o começo do trecho. Recomece na mudança: aquele compasso é o 1. |
| 3 | p = n + 1 | You counted one bar too few. The bar that starts with the change is already bar 1. | Você contou um compasso a menos. O compasso que começa com a mudança já é o compasso 1. |
| 4 | p = n − 1 | You counted one bar too many. The music stops at the end of a bar, so the silence is not a new bar. | Você contou um compasso a mais. A música para no fim de um compasso, então o silêncio não é um compasso novo. |
| 5 | p > n | You counted {x} bars too few. Follow the chords: they come in pairs, Am7 then Fmaj7. | Você contou {x} compassos a menos. Siga os acordes: eles vêm em pares, Am7 e depois F7M. |
| 6 | p < n | You counted {x} bars too many. Follow the chords: they come in pairs, Am7 then Fmaj7. | Você contou {x} compassos a mais. Siga os acordes: eles vêm em pares, Am7 e depois F7M. |

**The change** (levels 3–5)

| Id | English | Português |
|---|---|---|
| `arpIn` | The arpeggio came in and stayed. | O arpejo entrou e ficou. |
| `arpOut` | The arpeggio left and stayed out. | O arpejo saiu e não voltou. |
| `bassIn` | The bass came in and stayed. | O baixo entrou e ficou. |
| `bassOut` | The bass left and stayed out. | O baixo saiu e não voltou. |
| add when a fill sat at bar 4 | The fill later on changed nothing, so the count went on. | A virada mais adiante não mudou nada, então a conta seguiu. |

**Replay buttons**

| Button | Português | When | Plays |
|---|---|---|---|
| Count to the change | Contar até a mudança | always | The phrase from bar 1 through bar 8 and one bar of the next, 18 s, with the status counting the bars. Bar 9 has a crash and undoes this question's change (`arpIn` goes back to groove, and so on). Status there: "Change" / "Mudança" |
| Yours against the change | A sua contra a mudança | wrong only | From one bar before the earlier of the two points to one bar after the later. The change lands with a crash; the learner's mix-in is one stab, `chord([69,72,76], t, 1.2, 0, "keys")`, on their bar. Status: "The change" / "A mudança" and "You" / "Você". 6 to 16 s |
| Hear it again (`T_AGAIN`) | Ouvir de novo | always | The question clip |

## 4. Where they go in the session

Today: scale degrees 4, intervals 4, chords 4, frequency 6, harmonic mixing 3, studio 4 = 25 minutes.

**Recommended: the intervals slot becomes a rotating slot.** Six blocks and 25 minutes stay exactly as they are.

| Day | Block 2 (4 min) |
|---|---|
| Sunday | Intervals (12 questions) |
| Monday | Beatmatching (10) |
| Tuesday | Phrasing (10) |
| Wednesday | Intervals (12) |
| Thursday | Beatmatching (10) |
| Friday | Phrasing (10) |
| Saturday | Intervals (12) |

**What gives way:** intervals go from 7 days a week to 3, from 84 questions to 36. They are the right block to thin out:
interval drills out of context transfer less to real listening than scale degrees and chords do (Chenette, in
`teaching-principles.md`), and the chords block keeps using them. The cost is real: interval levels will move more
slowly, and each booth drill comes round only twice a week.

Why this slot: a timing drill between two pitch drills rests the ear, and the last block must stay the studio drill
because the plan and welcome screens read the studio name from the last position.

| Alternative | Session | Cost |
|---|---|---|
| Booth block every day, alternating the two drills | 29 min, seven blocks | Breaks "six blocks, 25 minutes", which the welcome screen promises |
| Booth block every day, paid for by frequency 6 → 4 min and intervals 4 → 2 | 25 min, seven blocks | Two shortened blocks; frequency at 7 questions and intervals at 6 give shakier level changes |
| Booth drills join the studio rotation | 25 min, six blocks | Each studio drill appears less than once a week |

## 5. Notes for the engineer

1. New modules go in `M`, `LES`, `ALL_MODS` and `WELCOME_BLOCKS` (welcome lines above). Set no `studio` flag, and leave
   them out of the Sunday mix. Add a `BOOTH_BY_DAY` array next to `STUDIO_BY_DAY`, indexed the same way (0 = Sunday).
2. **Keyboard clash.** Number keys pick a choice by position. At phrasing level 1 the choices are 2, 4, 6, so pressing
   "2" would select "4". Let a choice carry an optional `key`, used by both the key label and the key handler, and set
   it to the number itself for this drill.
3. Neither drill needs new audio assets. `irBuf(1.5)` and the groove already exist.
4. Every random choice comes from `r`, so the day's set stays stable. Draw `pre`, `k`, the change and the pitch once in
   `gen`, never inside a play function.
5. Loop A must stop at the exact end of the clip. `stopAll()` already clears sources, filters and status timers.

## 6. Checks before release

- **By ear, headphones and phone:** at level 1 a beginner hears the tick slide; Locked sounds like one hit; the tick is
  clear over the full groove without covering the kick.
- **Locked bias:** a low kick can seem to land slightly later than a bright tick. If Locked sounds like Ahead, delay
  every tick by a few ms and apply the same correction to all answers.
- **Crash:** `irBuf` is a dark room tail, used here in a new role. It must read as a crash.
- **First testers:** note the score per level. Aim for about 80 to 85%. The two values to change first are the level 5
  tempo difference (0.4%) and the level 4–5 highpass (400 Hz).

## 7. Decisions for the owner

1. Accept the rotating slot, with intervals on 3 days a week, or pay with a longer session.
2. Portuguese name of the phrasing drill: "Fraseado" (used in `README.pt-BR.md`) or "Frases".
3. Portuguese for Locked: "Encaixado" (proposed) or another word you use in the booth, such as "casado".
4. Whether 8-bar phrases are enough. A 16-bar level would need clips of up to 30 seconds.

## 8. Sources

Pages were read through a tool that returns a summary of the page, not its raw text. "Read in full" means the tool had
the whole page; "in part" means it did not.

**Read in full**

- [1] Digital DJ Tips, Learn to beatmatch: https://www.digitaldjtips.com/2011/02/learn-to-beatmatch/
- [2] Home DJ Studio, Beatmatching: https://homedjstudio.com/beatmatching/
- [3] Cursa, Bars, phrasing and starting on the one: https://cursa.app/en/page/dj-mixing-foundations-bars-phrasing-and-starting-on-the-one
- [4] DJ TechTools, Why you must understand phrasing: https://djtechtools.com/2014/11/16/how-to-dj-101-why-you-must-understand-phrasing/
- [5] Wikipedia, Phrasing (DJ), a short stub: https://en.wikipedia.org/wiki/Phrasing_(DJ)
- [6] Native Instruments, Phrase mixing: https://www.native-instruments.com/blogs/blog/phrase-mixing
- [13] University of Birmingham, news item on the 2014 Royal Society B study (not the paper): https://www.birmingham.ac.uk/news-archive/2014/keeping-to-the-beat-is-no-mean-feat-scientists-reveal-how-two-tracks-of-music-become-one
- Portuguese vocabulary: Cursa, BPM e beatmatching ("adiantadas ou atrasadas", "empurrar adianta, segurar atrasa"): https://cursa.app/pt/artigo/bpm-e-beatmatching-como-um-dj-encaixa-duas-musicas-sem-perder-o-ritmo
- Portuguese vocabulary: DJ.Studio, Beatmatching ("fora de fase", "frases de 8, 16 ou 32 compassos"): https://dj.studio/pt-br/blog/beatmatching

**Read in part**

- [7] Foster, Beffa and Lehmann (2021), Accuracy of tempo judgments in disk jockeys (all but the last 1,700 characters): https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2021.709979/full
- [12] Frontiers in Psychology (2015) 01232, on microtiming; its introduction reports Butterfield (2010): https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2015.01232/full

**Search summary only** (the pages did not load or came back empty)

- [8] Drake and Botte (1993), Tempo sensitivity in auditory sequences: https://link.springer.com/article/10.3758/BF03205262
- [9] Review quoting Drake and Botte: https://pmc.ncbi.nlm.nih.gov/articles/PMC3204043
- [10] Friberg and Sundberg (1995), Time discrimination in a monotonic, isochronous sequence: https://zendy.io/pdf-viewer/10.1121/1.413218
- [11] Temporal order thresholds, citing Hirsh (1959): https://link.springer.com/article/10.3758/BF03205865
