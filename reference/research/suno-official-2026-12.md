# Suno official guidance (researched 2026-12-05)

Scope: what Suno itself says (help.suno.com, suno.com/blog, suno.com/release-notes, suno.com/hub, suno.com/llms.txt). Anything else is marked *(non-official)*. Compared against `reference/suno.md`.

## 0. Big picture: Suno documents very little about lyric syntax

- Suno has **no official metatag / bracket-tag list or grammar.** The help center never uses "metatag"/"meta tag". Only official traces:
  - Release note 2026-07-09 "Lyrics improvements on Web": the web lyrics editor can now "Add labels like "Verse" and "Outro" to organize your lyrics" (structure labels), plus Lyricist (save example lyrics to guide generated lyrics), Variations (rhymes for a highlighted word/line), Autosave. https://suno.com/release-notes
  - Music Glossary defines Intro, Verse, Pre-Chorus, Chorus, Bridge, Outro, Hook, Refrain, Break as musical terms; its prompt tip is to "mix structural terms to guide song form (`verse-chorus-verse with extended bridge`)" and "layer production effects (`reverb-heavy ambient soundscape`)". It does not mention brackets or say where to put terms. https://help.suno.com/en/articles/9010177
- So everything in `reference/suno.md` § "Lyric formatting" (descriptors inside tags, `[Screamed]`, parentheses = backing vocals, ALL CAPS, hyphen flow, tags getting sung) is **community knowledge, not Suno's**. Not contradicted, just unofficial. Treat tags as strong hints, not commands. *(non-official consensus: https://undetectr.com/blog/write-lyrics-for-suno-ai, https://jackrighteous.com/pages/suno-ai-meta-tags-guide)*
- Field limits (Styles 1,000 / Lyrics 5,000 / Exclude 1,000) are **not published by Suno**; they are user measurements, re-measured unchanged on v6 launch day *(non-official: https://hookgenius.app/learn/suno-prompt-guide-2026/)*. Our table is consistent with that.

## 1. Lyrics field

- **Put scene/context in the Lyrics box, genre in Styles.** v4.5 help article "Create in V4.5: Better Prompts in Lyrics" (2025-05-02): "If you use the Style field to give genre-specific information, try adding more context for your songs directly in the Lyrics box." (The article now returns 404: https://help.suno.com/en/articles/5782977 ; wording via search snippet.) Implication for us: per-section descriptors (`[Verse: whispered, sparse]`) are in the spirit of official advice.
- **Instrumental:** leave the lyrics box blank in Custom mode (Suno hub, via search snippet): https://suno.com/hub/how-to-make-beats
- **Suno hub lyric craft tips** (via search snippet of suno.com hub/tool pages, https://suno.com/tools/lyrics-generator): read the draft aloud first; "a hook that returns with purpose gives the listener a thread"; specific images carry more weight than broad declarations; "one clear image can steer the lyric more than a pile of genre words".
- **Small, local direction cues work in plain language:** Suno hub suggests notes like "slow fade at the end" or "lift before the chorus" (snippet from suno.com hub pages). Fits section-tag descriptors.
- **Recommended lyric length/structure:** Suno gives **no official number**. Max generation is 8 min on all v6 models (https://help.suno.com/en/articles/13924929), so length is not the constraint; our "≤3,000 chars / 40–60 lines" target stays a community rule of thumb. *(non-official: verses 4–8 lines, choruses 2–4, 6–10 syllables per line, repeat chorus text verbatim so it is treated as the hook; https://songtoolbox.tools/blog/suno-prompt-guide , https://undetectr.com/blog/write-lyrics-for-suno-ai)*
- **Duration control (new, v5.5+/v6):** a Duration slider in the Create form picks song length (release note 2026-07-20, https://suno.com/release-notes). If lyrics get rushed, setting a longer Duration is an official lever, in addition to cutting lines.

## 2. Styles field

- **Conversational sentences are accepted** since v4.5 ("Create in V4.5: Detailed Style Instructions", now 404) and llms.txt: "Suno's latest models read rich, conversational prompts, so you can describe mood, instrumentation, structure, and texture in plain language." https://suno.com/llms.txt . v4.5 blog: "you can now use evocative descriptions" e.g. "uplifting nostalgic tones", "leaf textures", "melodic whistling"; blends like "midwest emo + neosoul" or "EDM + folk" "come together seamlessly". https://suno.com/blog/introducing-v4-5
  - **More precise than our notes:** our "10–15 comma-separated tags" is a community heuristic; Suno itself pushes descriptive phrases/sentences. Both work. Consider writing Styles as tags + 1–2 short descriptive phrases.
- **Term order:** only official hint is for beats (hub, via search snippet): "tempo, genre, rhythm style, instruments, and mood. Short sentences perform better than long descriptions, and beat instruments should be named directly." https://suno.com/hub/how-to-make-beats . No official statement on which position is weighted most.
- **Vocal descriptors belong in Styles:** "further define voice style with terms like "gritty" or "soft"", example `blues rock with gritty male vocal` + Vocal Gender Male. https://help.suno.com/en/articles/10153473 (Note: Suno's own example uses "gritty"; our vocal-clarity rule avoids it on purpose. No conflict, just our preference.)
- **Artist names — CORRECTION to reference/suno.md ("Artist names are ignored"):** Suno blog (2026-08-06): "when a prompt references a specific artist, we remove the artist's name and redirect the request toward descriptive musical characteristics." https://suno.com/blog/building-the-future-of-music-responsibly . So names are not simply ignored: they are **rewritten into style descriptors by Suno** (court filings, via MBW: artist "converted into a related style", https://www.musicbusinessworldwide.com/suno-admits-it-has-not-deleted-all-the-recordings-used-to-train-its-ai-in-answer-to-umg-and-sonys-laundering-lawsuit/). Practical rule unchanged: write the descriptors yourself so you control them (Suno's conversion is opaque and may get the prompt flagged).
- **Magic wand / prompt enhancement:** drop a few tags, click the wand, get a full style prompt; with My Taste on, the expansion is biased by your listening history. https://help.suno.com/en/articles/11362561

## 3. Exclude Styles

- Official: in Custom Mode → Advanced Options, first item is Exclude; "list anything you don't want in the track, such as instruments". https://help.suno.com/en/articles/3161921 . Matches our notes. Suno gives no syntax; plain comma list is fine.

## 4. More Options / sliders

| Control | Official statement | vs. reference/suno.md |
|---|---|---|
| Weirdness | "Safe" to "Chaos"; **50% is the normal expected result**. https://help.suno.com/en/articles/6141377 | Consistent. Note our ≤35% means "safer than default". |
| Style Influence | "how close you stay to your style input from Loose to Strong". Default not stated (*non-official*: 50). Same URL. | Our 75–80% is a community value, fine. |
| Audio Influence | Appears only with an audio upload / Voice; for Voices "have the Audio Influence slider up fairly high". https://help.suno.com/en/articles/11362369 | Missing from our table (only relevant with uploads/Voices). |
| **Variety** (v6) | "designed to introduce variety in your outputs by **adjusting and updating your style prompts**. If you'd like to retain full control of your style tags, reduce the Variety slider to 0." https://help.suno.com/en/articles/13924481 | **CONTRADICTION:** our table says "Variety: Normal". Normal lets Suno rewrite our Styles. For our carefully tuned Styles (delivery tags per character), set **Variety = 0**. *(non-official: default is Normal on v6/v6-mini; "Max" step may "differ significantly from your style input"; check the style text shown on the finished clip to see the rewrite.)* |
| **Max Mode** (v6) | "an option you can turn on for any generation when you want v6 to spend more on getting it right." Costs more credits. Recommended for: **songs longer than two minutes**, covers that should stay close to the original, transferring a style between songs, **keeping vocals and style consistent through the whole track**. "For quick ideas and shorter songs, standard mode is all you need." Same URL. | Consistent with "on for final take". Officially, our songs (>2 min, one lead with three deliveries) are exactly the Max-Mode case. "2× credits" is from the in-app UI/third parties, not the help center. *(non-official: some users report late-track quality not improved.)* |
| Vocal Gender | Custom mode → Advanced Options → Male/Female; "help guide", not a guarantee. https://help.suno.com/en/articles/10153473 | Consistent. |
| Duration | Slider in Create form to pick song length. https://suno.com/release-notes (2026-07-20) | We have "Auto" — fine; use Custom if lyrics feel rushed. |
| **"Personalize"** | Suno's name is **My Taste** (style augmentation via the magic wand), **enabled by default**; turn off via avatar → My Taste. https://help.suno.com/en/articles/11362561 | **Naming correction:** our "Personalize: Off" row should be "My Taste: Off" (it only affects wand/style augmentation). |

- Typing slider values into Styles ("weirdness 20%") does nothing; it's just text. *(non-official, obvious)*
- **Models:** v6 = "reliable, precise", recommended "for maximum control"; v6-wild = less predictable, "leans into genre-blending and results that move further from the prompt"; v6-mini = fast/free. All up to 8 min. https://help.suno.com/en/articles/13924737 , https://help.suno.com/en/articles/13924801 . Older models can no longer be chosen for new songs. → Use **v6**, not v6-wild, for our story songs.
- Credits: each generation = 2 songs, 10 credits. https://help.suno.com/en/articles/13924481

## 5. Personas / Voices / Inspire

- **Personas** capture "the essence of a song—its vocals, style, etc."; selecting one auto-fills Style of Music (review it before generating). Personas are public unless set private. https://help.suno.com/en/articles/3484161
- **Voices replaced the Personas button** in Create; Style Personas still live inside the Voices menu. https://help.suno.com/en/articles/11362433 . Voices = your own recorded voice (18+, verification phrase, 15 s–4 min clip, acapella best, Audio Influence high). FAQ still says Voices need v5.5 (may be stale after v6). Not relevant unless the user wants their own voice.
- Possible use for us: make a **Persona from a song whose female lead we liked** to keep the same singer across chapters (official feature; untested here).
- **Inspire (+Inspo):** pick a playlist of your own songs above the lyrics box; Suno takes mood/tempo/instrumentation from it. Tip: "short playlist of about 3 to 5 songs" for most control. https://help.suno.com/en/articles/6882753 → could carry the series sound (songs 03/04) into new chapters.

## 6. Editing tools and when Suno recommends each

- **v6 natural-language editing:** "Change one section while preserving everything else", e.g. "Change the chorus so it's sung by a gospel choir"; "Update a single lyric without rebuilding the entire song" (e.g. "love"→"light"). In Simple mode you can just describe the result; "You don't need to choose a tool such as Cover, Remix, or Extend". https://suno.com/release-notes/introducing-v6 , https://help.suno.com/en/articles/13924481 → **New vs. our notes:** fix a single mis-sung word with a lyric edit instead of regenerating.
- **Replace Section / Song Editor** (Pro/Premier): highlight region → Replace (optional prompt, e.g. "Make this section sound dreamier") or Edit Lyrics → Replace Section; two versions generated, pick one, then a Whole Song is built. Also: drag sections to rearrange, "+" to insert a section (set beat count + lyrics), crop/delete, fades, drag the boundary to blend transitions. No official min/max section length. https://help.suno.com/en/articles/3271873 , https://help.suno.com/en/articles/6141505
- **Extend:** Remix/Edit → Extend, drag the marker to where the new part starts, add lyrics/style for the extension, then "Get Whole Song" stitches it. Quick Extend = seamless continuation; llms.txt says Extend can add at start, middle or end. https://help.suno.com/en/articles/2409601 , https://suno.com/llms.txt
- **Remaster** — more precise than our note: for tracks whose "structure, lyrics, and performance" you like; can improve sound quality, instrument/vocal balance, **make vocals clearer**. Variation strength: **Subtle** ("cleaner mix, smoother balance, or clearer pronunciation"), **Normal** (default; faithful but fresher), **High** (bigger changes incl. vocals). "Remaster is not intended for changing lyrics or drastically altering the musical style." https://help.suno.com/en/articles/8105281 → For crunchy vocals (song 04 lesson): **Remaster → Subtle** first.
- **Cover:** "transform the style of an existing song while keeping the melody"; for bigger changes (vocalist, style, timing). Max Mode recommended when the cover should stay close to the original. https://help.suno.com/en/articles/2872257
- **Stems:** Auto Split (up to 12 stems, 50 credits), Split from Mix (one part + rest, 10 credits; recommended when you need just vocals), Advanced Split (Premier, ~100 instruments, 10/stem). https://help.suno.com/en/articles/13925185
- **Studio** (Premier, multitrack, MIDI export), Studio 2.0 (2026-08-13: MIDI, stem separation, FX), Chat assistant (BPM-aware), Clip Info panel shows a clip's lyrics + style tags (useful to see what Variety rewrote). https://suno.com/release-notes , https://help.suno.com/en/articles/14556737

## 7. Other v6 changes worth knowing

- Mashups (combine your songs, describe how), Sampling (section → isolate instrument → new beat), multimodal input (text, voice memo, image, video), vibe prompts ("feels like midnight on a rooftop"). https://suno.com/release-notes/introducing-v6
- Custom Models auto-upgraded to v6. https://help.suno.com/en/articles/13924481
- Speech (beta, 2026-10-01): speech + soundtrack in one take — possible for spoken boss yells/intros, untested. https://suno.com/release-notes
- Suno MCP (beta, 2026-10-28): covers/extensions/mashups from library via MCP. https://suno.com/release-notes

## 8. Action items for reference/suno.md

1. Variety: change "Normal" → **0** (official: only way to keep our style tags unrewritten).
2. Rename "Personalize" → **My Taste** (on by default; affects wand/style augmentation).
3. Artist names: "removed and converted to descriptors by Suno", not "ignored"; keep writing our own descriptors.
4. Remaster: add **Subtle** strength as first fix for unclear vocals.
5. Add v6 single-lyric / section natural-language edits as the fix for one bad word/line.
6. Note that bracket-tag/parentheses rules and the char limits are community knowledge (Suno publishes none).
7. Optional: add Duration as lever for rushed lyrics; Audio Influence row; Persona/Inspo for a consistent lead across chapters; use v6 (not v6-wild).
