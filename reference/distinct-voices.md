# Distinct voices in one Suno song (v6)

Researched 2026-12-05. Goal: three clearly different **female** singers in one song (girl-group style). Labels used below: **[OFFICIAL]** = suno.com / help.suno.com. **[COMMUNITY]** = third-party guides and creator tests, which are anecdotal. **[MCP]** = read from the Suno MCP tool schemas (no credits spent).

## TL;DR

- **One generation cannot lock three singers.** Suno renders the whole song as one mix. Section tags only *suggest* voices; they do not assign them. Same-gender pairs are the **hardest case**: the voices often come out nearly identical, and harmonies turn into a choir-like blur. [COMMUNITY: 2525Family v6 article, Oct 2026; Jack Righteous, Jul/Sep 2026]
- Suno has published **no official tag syntax** for multiple singers on v6. All bracket-tag advice comes from community tests on older models. [COMMUNITY: blakecrosley guide, Dec 2026]
- The only reliable lever is a **separate voice per generation step**: a Voice/Persona (`voice_id`) on each extension, or covers followed by stems and comping. Each step takes exactly **one** `voice_id`. [MCP]
- So: tags give you contrast in delivery, while **Voices plus a multi-step build** give you different singers.

## 1. Official facts

| Topic | What Suno says | Source |
|---|---|---|
| v6 launch | 9 Sep 2026: v6, v6-wild and v6-mini. All earlier models are retired. | v6 FAQ, Introducing v6 |
| Section editing in v6 | "Edit part of an existing song using plain language", e.g. *"Change the chorus so it's sung by a gospel choir."* Replace Section, Extend and Cover are all powered by v6. | Introducing v6, What's new in v6 |
| Replace Section | Pro/Premier. Highlight a region, edit its lyrics, then Recreate Section. You get 2 versions, then a new Whole Song. | help article 3271873 |
| Voices vs Personas | The **Voices** button replaced Personas in Create. **Style Personas still live inside the Voices menu.** You can make a Voice from a library song via *Create > Voice* (formerly *Make Persona*). A Persona captures a song's style and feel; a Voice captures a singing voice. The two can be combined. | Voices FAQ, suno.com/voices |
| Own-voice Voices | You record or upload 15 s to 4 min of singing, pick the best 2 min, then verify by reading a random phrase aloud, which Suno compares with the singing. Requirements: 18+, Pro/Premier (limited on Free), supported regions only. Clean a cappella gives the best result. | suno.com/voices |
| Own voice only | A verified Voice is **private to your account** and must be **your own voice**. Others can cover or extend your songs if remixing is allowed, but "new vocals use Suno's own voices, never yours". | suno.com/voices, Voices FAQ |
| Public Personas | Personas are **public by default**. Public ones can be used by other people and get their own page. You can toggle them private. | help article 3484161 (What are Personas?) |
| If it doesn't sound like the Voice | Raise **Audio Influence**. | Voices FAQ |
| Model compatibility | **Contradictory.** The Voices FAQ still says "select v5.5", but v5.5 is retired. Suno has not stated whether v6 supports own-voice Voices. Check the model dropdown after loading a Voice. Style Personas do work on v6 (third-party APIs list persona support for all three v6 models). | Voices FAQ (edited Mar 2026), blakecrosley, EvoLink docs |
| Max Mode | Suno lists keeping vocals and style consistent through a whole track as a use case. Costs 2× credits. | v6 docs via blakecrosley |

**MCP specifics [MCP]:**
- `audio-create`, `audio-extensions-create` and `audio-covers-create` each take **one** `voice_id`.
- `voices-list` has `own` and `loved` collections, and its `query` "finds the user's own voice or any **public** one they may sing in". So public Personas made by others can be used.
- On extensions, `audio_influence` means how closely the continuation follows the **source clip**. On create, it means how closely the vocals follow the `voice_id`.
- An extension returns only the new part. Join the chain with `audio-full-song`.
- Replace-Section-style edits go through `audio-create` with `reference_audio_ids` plus a plain-language `description`.

## 2. Community techniques in a single generation

| Technique | Notes |
|---|---|
| Announce the group in **Styles** | e.g. `K-pop girl group, three female vocalists trading lines, rapped and sung`. One guide says "K-pop girl group" triggers the trade-off format. "duet" or "trio" in Styles counts as a trigger for some testers; other testers say it isn't needed (conflicting). |
| One label per singer, the same every time | `[Verse 1: Name, …]`, `[Verse 2 - Female Singer]`, `[Verse 1 \| Female Vocal]`. The syntax (colon, dash or pipe) matters less than **consistency**. Use `[All]`, `[Group]` or `[Harmony]` for shared lines. Character names alone give same-gender separation "not very high" success (note.com, not verified on v6). |
| Separate by **role and delivery**, not pitch | v6 ignores most pitch words: "young/bright/light head voice" did not reliably move pitch, and take-to-take variation was larger than the prompt effect (AI音楽メモ, Sep 2026). Contrast in **delivery** carries much better: rap vs whisper vs belt. A separate `[Rap Verse]` section reads as a different person more than any timbre adjective does. |
| 2–3 descriptors per voice | More than that dilutes the signal or gets sung. Use one tone word plus one delivery word plus one production word. |
| Production and arrangement cues per section | Untested on v6 for singer identity, but plausible and cheap: dry close-mic vs big reverb, sparse vs full arrangement, `[Whispered]`, stacked doubles on the belter. A different backing per section makes the ear hear a different singer. |
| Few switches | Keep to about 4–6 voice handoffs per song and switch on **section breaks**. v6 also switches voices at line breaks and after `!` or `?` (note.com, Sep 2026), so don't put a handoff mid-line. |
| Don't over-tag | Tagging every split makes errors more likely (note.com v6 duet guide). |
| Vocal Gender option | For **m/f** duets, setting it made splits *worse* (note.com). For an all-female song, setting **Female** is fine and stops male voices from appearing. |
| Exclude Styles | Fill it in. One tester saw female pitch rise once excludes like `baritone, choir` were restored. Add `male vocals, choir, unison vocals` for us. |
| Variety = Off | Keeps the Styles text as written (52 of 54 takes in one test). |
| Volume of takes | Expect a low hit rate. One v6 m/f duet test got the intended split in about 10% of takes. Generate 4+ and keep the best. |

**What does NOT work:** artist names; pitch or age adjectives as the main separator; `[Persona A]`/`[Persona B]` tags (they don't call saved Personas); expecting `[Both]` to give real harmony (it usually becomes lead plus pad); separating singers with stems afterwards (stems split vocals from instruments, **not singer from singer**).

## 3. Multi-step workflows

1. **Extend with a different `voice_id` per section** (most direct)
   - Generate section 1 with Voice A. Extend at a clean cut point (after the singer stops, on a drum fill) with Voice B and only that section's lyrics. Continue the same way, then join with full-song.
   - Known v6 problem: the previous voice can **bleed** into the first lines after Extend, or fail to switch at all (Jack Righteous, Sep/Oct 2026).
   - Fixes:
     - Cut on an instrumental gap.
     - Open the new section with the new singer straight away.
     - Change one variable per retry.
     - Repair a bad seam with Replace Section, selecting surrounding context and not a single syllable.
     - Use standard v6, not wild.
   - Expect the arrangement to drift a little across seams.
2. **Replace Section / plain-language edit**
   - Take a finished song and rewrite one region, e.g. *"make verse 2 a low, dry, deadpan female rap"*.
   - Good for fixing one section. You can't pass a `voice_id` to a section edit, so this changes the delivery, not a locked singer. Budget 2–5 tries per seam.
3. **Covers, then stems, then a DAW comp** (most control, most work)
   - Cover the same base song once per Voice. Split each cover into stems. Comp the vocal sections over one instrumental stem in a DAW (Audacity or BandLab are enough).
   - Covers are **not sample-aligned**, so expect manual timing and level work. Stem bleed and reverb tails can show.
   - This is the community's recommendation whenever exact who-sings-what matters (Jack Righteous).
4. **Personas or Voices on whole songs**
   - Two Personas can't sing in one generation.
   - Voice drift between songs still happens on v6, and v6 is widely reported as *less* consistent than v5.5 for Personas.

## 4. v6 vs older versions

- v6 adds more vocal timbres than v5.5 (v5.5 was criticised for "recycling the same handful of voices").
- v6 **female voices are lower and more mature** by default, about one semitone lower than v5.5 in one measured test. This works against an airy high soprano, so lean on delivery, falsetto, whisper and reverb, and on take selection.
- v6 has plain-language section editing and single-lyric swaps, which are new and useful for repairs.
- Persona/Voice consistency is reported weaker on v6. Whether own-voice Voices work on v6 is officially unclear.
- Suno has published no v6 tag docs. All tag lists date from v5.5 or earlier, so test them.

## Recommended recipe for our three voices

**Tier 1: single generation (cheap, try first).** Separate the three by role, delivery and production, not by pitch words.

Styles (prepend to the genre blend, about 3 vocal tags):
```
K-pop girl group, three female vocalists trading lines, husky deadpan female rap, airy breathy soprano, powerful belting female lead, clear upfront vocals
```
Exclude Styles: `male vocals, choir, unison vocals, distorted vocals, muffled vocals, vocal fry, lo-fi`
More Options: Vocal Gender **Female**, Variety **Off**, Style Influence about 80%, Weirdness ≤ 35%, then 4+ takes and keep the best.

Section tags, used consistently and each starting a new section:
```
[Verse 1: Peggy, low husky alto rap, deadpan, dry close-mic, sparse 808]
[Verse 2: Sora, airy breathy soprano, head voice, soft, big reverb, minimal pads]
[Verse 3: Soulmayhem, powerful belted lead, full chest voice, full band]
[Chorus: Soulmayhem lead, (Sora high harmony)]
[Bridge: All, three-part harmony]
```
- Give Peggy a real `[Rap Verse]` structure: short punchy lines with rhythm, the hyphen trick, and no long held notes.
- Give Sora long vowels, `[Whispered]` ad-libs and her own sparse instrumentation.
- Give Soulmayhem the ALL-CAPS belts and the key-lift chorus.
- The contrast should also show in the **lyric shape**, not only in the tag.

**Tier 2: if all three still sound like one singer (recommended for the final take).**

1. Make three **Style Personas**, one per character. For each, generate a short single-singer song (only that voice's description in Styles, everything else the same genre). Pick the take with the most distinct voice, then *Create > Voice*, name it, set it **private**. Do not use your own or any real person's voice.
   - Cost: 3 small generations, plus the Persona fee if it still applies.
   - Optionally search public Personas (`voices-list` query, or the "loved" collection) for fitting female voices.
2. Build the song in segments:
   - `audio-create` intro + Verse 1 with Peggy's `voice_id`.
   - `audio-extensions-create` at a clean instrumental gap with Sora's `voice_id` and the Verse 2 lyrics.
   - Another extension with Soulmayhem's `voice_id` for Verse 3 and the chorus.
   - Join with `audio-full-song`.
   - Keep `style` identical in every step, keep `audio_influence` moderate to high so the instrumental stays consistent, and use standard v6.
3. Repair seams or voice bleed with Replace Section (`audio-create` + `reference_audio_ids`). For the trio hook, let the lead Persona sing it and ask for `(harmony)` backing. A real three-voice chord is not achievable in one step.
4. **Before spending credits**, check that `voice_id` is accepted on v6: open Create with a Voice loaded and look at the model dropdown (the official docs contradict each other).

**Tier 3 (perfectionist):** covers of one base song per Persona, then `audio-stems-create`, then a comp of the sections in Audacity. Full control, but manual alignment.

## Sources

Official:
- Introducing v6: https://suno.com/blog/introducing-v6
- v6 FAQ: https://help.suno.com/en/articles/13924481
- What's new in v6: https://help.suno.com/en/articles/13924801
- Suno Voices page: https://suno.com/voices
- Voices FAQ: https://help.suno.com/en/articles/11362433
- What are Personas?: https://help.suno.com/en/articles/3484161
- Replace Section: https://help.suno.com/en/articles/3271873
- Personas launch: https://suno.com/blog/personas

Community (anecdotal):
- Jack Righteous, "Can Suno Use Multiple Personas in One Song?" (Jul 2026, upd. Sep 2026): https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/can-suno-use-multiple-personas-duets-bands-ai-casts
- Jack Righteous, "V6 Voice Drift / Persona bleeding after Extend" (Sep 2026, rev. Oct 2026): https://jackrighteous.com/en-us/blogs/guides-using-suno-ai-music-creation/suno-v6-voice-persona-drift-extend-bleeding-sections-fix
- Jack Righteous, "Change the Voice in Suno Without Starting Over" (rev. Sep 2026): https://jackrighteous.com/en-us/blogs/guides-using-suno-ai-music-creation/change-voice-in-suno-without-restarting
- 2525Family, "Suno's voice is guidance, not specification (v6)" (Oct 2026): https://note.com/2525family/n/n92e51ed95957?hl=en
- Amanaka645, "[Suno v6] Definitive Guide: Duets" (Sep 2026): https://note.com/g_s_f/n/nae10c2244559?hl=en
- AI音楽メモ, "Did the voice change in Suno v6?" (Sep 2026): https://note.com/ai_music_memo/n/nd6d0889bf001?hl=en
- Blake Crosley, "Suno Guide: Tags, Meta Tags & Prompts (v6 Update)" (Dec 2026): https://blakecrosley.com/guides/suno
- Songsmith, "Suno Personas & Voices" (upd. Oct 2026): https://songsmith.studio/blog/suno-personas-guide
- AceTagGen, "83 vocal tricks" (Apr 2026): https://acetaggen.com/blog/vocal-trick-sheet-make-suno-sing-like-you-imagine
- MixMasterAI, girl-group style prompts: https://www.mixmasterai.co/suno-prompts/artist/blackpink-style
- audiwave, K-pop on Suno: https://audiwave.ai/ai-music/make-a-k-pop-song-on-suno
- suno.hk (unofficial) v6 overview: https://suno.hk/blog/suno-v6-now-available/
- Habr comments (tag stacking `[Woman][Female voice]`): https://habr.com/en/articles/834764/comments
