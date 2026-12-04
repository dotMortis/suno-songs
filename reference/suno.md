# Suno reference

Researched Dec 2026. The user's Suno is on **v6** (Advanced mode).

## Field limits

| Field | Limit | Practical target |
|---|---|---|
| Lyrics | 5,000 chars | ≤ 3,000 chars / 40–60 lines; longer gets rushed or cut |
| Styles | 1,000 chars | 10–15 comma-separated tags is followed most reliably |
| Exclude Styles | 1,000 chars | list unwanted sounds here instead of writing "no X" in Styles |
| Title | ~80 chars | |

Text beyond a limit is cut off with no warning.

## Lyric formatting

- Section tags on their own line with a blank line around them: `[Intro] [Verse] [Pre-Chorus] [Chorus] [Breakdown] [Bridge] [Outro]`.
- Descriptors inside a tag work: `[Verse: melodic rap, palm-muted guitar]`, `[Breakdown: half-time, screamed]`.
- Performance tags: `[Screamed]`, `[Growl]`, `[Shouted]`, `[Rap]`, `[Melodic Rap]`, `[Gang Vocals]`, `[Choir]`, `[Whispered]`, `[Fiddle Solo]` (solos are hints, not guaranteed).
- `(parentheses)` are sung as backing vocals / call-and-response, e.g. `(Heave! Ho!)`. Max one or two per line, never instructions inside.
- Misspelled tags, long sentences in brackets, or tags in the middle of a lyric line may get **sung**.
- ALL CAPS pushes intensity (good for screamed lines).
- Hyphenated words (`run-run-running`) push a fast rap flow.
- **Artist names are ignored in Styles.** Translate them into descriptors.

## More Options (v6 UI)

| Option | What it does | Recommended |
|---|---|---|
| Exclude Styles | sounds to avoid | per song |
| Vocal Gender | lead singer gender | match the song's lead (song 01: Female) |
| Duration | Auto / Custom | Auto |
| Max Mode | more compute, more consistency across the song, **costs 2× credits** | Off while testing, **On for the final take**; helps genre-switching songs |
| Weirdness | creative risk | 40–50% for fusions; lower (~35%) if messy |
| Style Influence | how strictly Styles are followed | 75–80%; raise to ~85% if the genre drifts |
| Variety | variation between generations | Normal |
| Personalize | bias toward the user's taste | Off |

Change one slider at a time between generations.

## Proven style blend (song 01)

Santiano (shanty folk rock) + Sueco (pop-punk / emo rap) + Bring Me the Horizon (metalcore / electronic):

```
shanty metalcore, emo rap verses, pop punk, stomping sea shanty, fiddle, accordion, tin whistle, male gang vocals choir, female lead vocals, screamed breakdowns, drop-tuned guitars, dark industrial synths, anthemic, 145 BPM
```

Artist descriptors for remixing:
- **Santiano**: sea shanty, folk rock, stomping drums, fiddle, accordion, tin whistle, bagpipes, deep baritone, male choir, gang vocals, call-and-response, anthemic, key-lift final chorus, ~100–130 BPM, often 6/8.
- **Sueco**: pop punk, emo rap, melodic sing-rap verses, trap hi-hats, palm-muted power chords, shouted hooks, short songs (~2:40), ~150 BPM.
- **Bring Me the Horizon**: metalcore, electronic rock, industrial synths, drop-tuned guitars, breakdowns, harsh screams vs. clean anthemic chorus, glitch, cinematic, ~128–144 BPM.

## Distinct voices

Default from song 04 on: one female lead, characters told apart by delivery (aggressive / soft / soaring); see `CLAUDE.md` step 3. `distinct-voices.md` covers multi-singer options if ever needed.

## Vocal clarity (lesson from song 01: voices too distorted)

Part of this is Suno itself (v6 still adds shimmer/crackle on dense mixes), but the prompt can reduce it:
- Never put "distorted", "gravelly", "raspy" or "lo-fi" next to the vocal description. Write "distorted guitars" only if you really need them; "heavy guitars" is safer.
- Add `clear upfront vocals, clean polished mix` to Styles and `distorted vocals, muffled vocals, vocal fry, lo-fi` to Exclude Styles.
- Fewer layers = cleaner voice: drop instruments that aren't essential.
- Keep Weirdness ≤ 40% and use **Max Mode** for the final take (better audio quality).
- Download as **WAV** (Pro/Premier) instead of MP3, so compression doesn't add more artifacts.
- If a take is great but crunchy: try **Remaster**, or **Replace Section** on the bad part, rather than regenerating everything.
