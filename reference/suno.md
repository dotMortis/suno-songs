# Suno reference

Updated 2026-12-05. The user's Suno is on **v6** (Custom/Advanced mode). Sources with links: `research/suno-official-2026-12.md` (Suno's own docs) and `research/suno-community-2026-12.md` (pro creators and community tests).

Suno publishes **no official tag grammar and no field limits**. Everything about brackets, parentheses, caps and limits below is community knowledge: strong hints, not commands.

## Field limits

| Field | Limit | Practical target |
|---|---|---|
| Lyrics | 5,000 chars | **1,800–2,200 chars**, 200–350 words (rap-heavy: up to ~500) |
| Styles | 1,000 chars | **250–450 chars** |
| Exclude Styles | 1,000 chars | **3–5 short nouns** (longer lists leak the excluded sounds back in) |
| Title | ~80 chars | |

Text beyond a limit is cut off with no warning.

## Song length

v6 quality drops in the **last third of long songs**, audible from about 2 minutes on busy arrangements. Aim for **under ~3:30**: two or three short verses, an identical chorus, one bridge. A story that needs more gets two generations: part one, then **Extend** for the rest (cut at a clean boundary, start the extension with a section tag).

## Styles

- **Write sentences, not a tag pile.** v6 reads prose literally; 65% of Suno-featured v6 songs use sentences or semicolon phrases.
- **Order:** genre + BPM → the voice (identity, then how it changes per section) → instruments, each with a job → one production line. Earlier words weigh more.
- **Vocal cues go in both places**: in Styles *and* in the section headers. Either alone fails on v6 (right singer with wrong pacing, or the cue ignored).
- **Describe dynamic contrast.** If Styles describes one flat energy (only "anthemic"), v6 ignores quiet section tags. Say where it is hushed and where it opens up.
- **Vocal placement:** `lead vocal dry and upfront` (the most common cause of muffled v6 vocals is that nobody asked for an upfront vocal).
- **Direction words work** (dry, warm analog, close-mic'd, sparse, polished). **Verdict words do nothing** (professional, high quality, viral, masterpiece). Numbers for mix values backfire.
- **Artist names:** Suno strips them and converts them into its own descriptors. Translate artists into descriptors yourself so you control them.
- Write what you want; "no X" in Styles may keep only the X. Unwanted sounds go into Exclude Styles.
- Avoid self-contradictions in one breath ("whispered belting", "intimate stadium"). Describe change over time instead ("starts hushed, opens into a soaring chorus").

## Lyrics

### Structure

- Section tags on their own line with a blank line around them. **Number verses** (`[Verse 1]`, `[Verse 2]`) so each gets its own melody.
- **Repeat the chorus word for word** so it is recognised as the hook. New story goes into verses, not the chorus.
- **Describe the intro**: `[Intro: 4 bars, synth bass only]`. Otherwise v6 often plays 30–60 s before the first word.
- **End explicitly**: `[Final Chorus]` → `[Outro: …]` → `[End]` (works ~85–90% of the time).
- Story songs: Verse 1 sets the scene with one concrete image; every later verse adds a **new fact or consequence** (a verse that retells the last one sounds like it too); the bridge brings a new perspective; the final chorus is earned.

### Section headers carry delivery and arrangement

- Put the delivery **and an arrangement change** in the header: `[Verse 2: hushed whisper, music box and pads only]`, `[Chorus: full band enters]`. Bare labels often roll by with no audible change on v6.
- Keep a header to a few words (2–4 cues, never a sentence). Long bracket text gets sung.
- Put a short `[Break]` or instrumental bar before a big delivery switch.
- Don't change singer, tempo, genre and emotion all at once in one section.

### Line length

| Line type | Target |
|---|---|
| Sung verse | 6–8 syllables (12-syllable lines get "read, not sung") |
| Chorus / soaring | 4–8 syllables, ending on an **open vowel** (ay, oh, oo, ah) that can be held |
| Rap | 10–12 even syllables; plain, evenly metered bars beat complex internal rhyme |
| Whisper | 2–6 words; long lines slide back into singing |

Lines in the same position of a section stay within ±2 syllables. Natural stress and breath points matter more than an exact count.

### Marks that steer the voice

- `(parentheses)`: backing vocals / call-and-response, max one or two per line, never instructions.
- Inline ad-libs: `line [hey!] line`, one word each, 2–3 per verse. **v6 no longer adds ad-libs or doubles by itself**: write them in.
- `*steel clash*`: asterisks mark a sound effect that should not be sung.
- **ALL CAPS** only on climax lines; caps everywhere kills the effect.
- Hyphens tighten a rap flow (`run-run-running`); too many garble it. Commas give micro-breaths, periods hard resets. Put commas mid-line, not at line ends.
- Stretch a held word: `fa-a-a-ar`. Stutter: `w-w-wait`.
- Misspelled tags, prose in brackets, or tags in the middle of a line may get **sung**.

### Rushed or flat verses

First cut about a third of the syllables or split lines at breath points. Then check the BPM the lyrics were written for (lines written for 90 BPM rush at 130). Then try a longer **Duration**. *Untested:* `[Silence]` at the end of every line.

## Vocal deliveries

- **Rap:** Suno defaults to melody. Push it in Styles ("aggressive rap, tight to the beat, dry and forward") and in the header. If a part comes out sung, shorten it into clipped rapped lines with pauses.
- **Whisper:** the weakest delivery. It needs all four: a header tag, very short lines, a sparse arrangement in the header, and "hushed/intimate" somewhere in Styles.
- **Soaring:** short lines ending on open vowels, full arrangement in the header, key change on the final chorus.
- Multiple characters in one voice can still drift or merge. Map who leads every section, including the final chorus. `distinct-voices.md` covers real multi-singer setups (Voices plus a multi-step build).

## Vocal clarity

- Never put "distorted", "gravelly", "raspy" or "lo-fi" near the vocal description. "heavy guitars" is safer than "distorted guitars".
- **Arrangement density is the main cause of muffled vocals.** Drop one instrument before rewriting anything else.
- Heavy distorted guitars get the worst reviews on v6; no prompt fix is known. Only v6-wild is suggested as a workaround.
- A vocal buried from bar 1 is a prompt/arrangement problem; Max Mode and Remaster won't fix it. Stems plus EQ is the real fix (instrumental −2–3 dB at 250–350 Hz, vocal +1.5–3 dB at 2–5 kHz).
- *Untested:* `Broadway musical clarity` in Styles for diction.
- **The user dislikes the distorted hardcore kick/bass** (song 09, round 4): `hardstyle kicks`, `hardcore kick drops`, `artcore` put it all over the song and also made the vocal sound distorted. `orchestral` / `cinematic` / `epic` with a sung lead pulled the voice toward **musical-theatre** singing, which the user didn't want. So don't try `Broadway musical clarity` either.

## More Options (v6 UI)

| Option | What it does | Our setting |
|---|---|---|
| Model | v6 = precise, follows the prompt; v6-wild = moves away from it; v6-mini = free drafts | **v6** for finals, v6-mini for structure drafts |
| Exclude Styles | sounds to avoid | per song, 3–5 nouns |
| Vocal Gender | a hint for the lead | **Female**; unset if a male villain sings, and then every section header names the gender (`female` / `male`). Not reliable (song 08): if the voices still mix up, go Female and drop the male part |
| Duration | Auto / custom length | Auto; longer if lyrics rush |
| Max Mode | more compute (extra credits); officially for songs > 2 min and for keeping vocals consistent | **On from the first generation** (user's standing choice, Dec 2026: our lyrics are usually a one-shot). If a take needs polishing anyway, a Max Mode Cover at Audio Influence 85% keeps it |
| Weirdness | Safe ↔ Chaos, 50% = Suno's normal | **≤ 35%** (clarity over surprise) |
| Style Influence | Loose ↔ Strong adherence to Styles | **75–80%**, ~85% if the genre drifts |
| Variety | lets Suno **rewrite your Styles** before generating | **0**: anything higher overrides our tuned Styles |
| My Taste | (avatar menu) biases the magic wand by your listening | **Off**; skip the magic wand |

Change one slider at a time, and keep sliders identical across songs in the series unless a song needs otherwise.

## Generating and fixing

1. Generate **4–6 takes** (each generation gives 2). Listen to both of a pair before changing anything. The pros generate far more (up to 100 versions) and keep only the best.
2. Change **one variable** per round and note what changed.
3. **Don't use Replace Section** (user, Dec 2026: "it's bad"; it also made song 06 worse). Fix weak parts by changing the lyrics or headers and making a new **Cover** of the best take, or a fresh generation. Old notes, kept for reference: Replace Section (2–5 tries per section; pick a span with a musical handoff, not a single syllable; the minimum span is **10 seconds**, so for a short glitch, extend it to whole lyric lines on either side). A single mis-sung word: v6's plain-language lyric edit (results are mixed; fall back to Replace Section).
   - *Lesson (song 06):* a short vocal warble could not be fixed this way: replacing the 10+ s section through the MCP made it worse. Suno's listener (audio-listen) also called a bad take clean, so only trust the user's ears for glitch checks.
   - *What did fix it (song 05):* a **Cover** of the whole take with the same lyrics and Styles, **Audio Influence 85%** and Max Mode on, other sliders unchanged. It kept the song and re-sang the vocal without the warble. Try this when Replace Section fails.
4. Clear but slightly crunchy vocals: **Remaster → Subtle**.
5. Download once at the end, as **WAV** (Pro/Premier).

Untested options for series consistency: a **Persona** (in the Voices menu) saved from a clean take, or **+Inspo** with a playlist of 3–5 of our songs. A single Persona may resist switching between rap, whisper and belt; test it before adopting.

## Artist descriptors (song 04 blend)

- **Santiano**: sea shanty, folk rock, stomping drums, fiddle, accordion, tin whistle, bagpipes, deep baritone, male choir, gang vocals, call-and-response, anthemic, key-lift final chorus, ~100–130 BPM, often 6/8.
- **Sueco**: pop punk, emo rap, melodic sing-rap verses, trap hi-hats, palm-muted power chords, shouted hooks, short songs (~2:40), ~150 BPM.
- **Bring Me the Horizon**: metalcore, electronic rock, industrial synths, drop-tuned guitars, breakdowns, harsh screams vs. clean anthemic chorus, glitch, cinematic, ~128–144 BPM.
