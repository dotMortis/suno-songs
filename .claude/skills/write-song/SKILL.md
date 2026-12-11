---
name: write-song
description: Write the Suno song for a planned chapter: run story, lyrics, Styles and settings, delivered as songs/NN-slug/song.md. Use when the user wants to write, draft or rewrite a chapter's song.
---

# Write song

Turn a planned chapter from `STORY.md` into a paste-ready Suno song. The pros who chart with Suno write every lyric themselves, keep prompts plain and lean on many takes; this skill writes like that. Every Suno rule cited here lives in `reference/suno.md`.

## 1. Get your bearings

Read:
- the chapter's section in `STORY.md` (beats, spotlight, sound, open points)
- all three `characters/*.md` (level, abilities, traits, delivery tag)
- `songs/NN-slug/research.md` and, if present, `sound.md` (the chosen option)
- `reference/suno.md`
- the latest `songs/*/song.md` and every `songs/*/feedback.md`

If the chapter is missing or has *Open* points, hand back to the `CLAUDE.md` workflow (intake, research) first.

Done when: you know the cast (who is present, who is absent, which villain sings), each present character's decisive moment, the chosen sound, and every lesson from the feedback files.

## 2. Plan the song

First write the **run story**: one bullet per beat or boss, in order, each with a real mechanic or yell from `research.md`.

Then build the **section map**, a table with one row per section: section, who leads, delivery, arrangement, beat, planned words. Rules:

- **One lead voice, three deliveries.** The whole party is one female lead; characters differ by delivery, not pitch. Each character's delivery tag is in her file. A section has one delivery; switch only at section breaks, with a `[Break]` or instrumental bar before a big switch.
- **The arrangement follows the delivery**: sparse and hard under Peggy, quiet and bare under Sora, full band under Soulmayhem.
- **Equal spotlight, measured in airtime.** Airtime is a character's **word count**, never her line count: a rap line carries ~10 words, a whisper line ~3, so equal lines can hide a 2:1 split. Every *present* character gets her own verse, one decisive moment where her ability wins the fight, a line in the chorus, and at least two-thirds of the leader's airtime. A whisper character earns her words through more or longer sections, keeping her lines short. An absent character appears only as the chapter's spotlight note says, and only as she is now: no line may promise or hint at her return unless the user confirmed it.
- **Every verse adds a new fact or consequence**, usually one boss or beat per verse. A verse that retells the last one sounds like it.
- **Occasion songs** (a birthday, a celebration) are party songs first, not run stories: a big sing-along chorus with gang vocals and ad-libs, bright party rap for Sora instead of whispers, and the mood carried by every character by the end. End on a character's punchline, never on a cute `*sound effect*` (song 07 feedback).
- **Length budget:** under ~3:30, so about 2–4 short verses, one 4-line chorus repeated word for word, one bridge or breakdown. If the beats don't fit, merge beats into one verse, or plan part one plus an Extend (`reference/suno.md`, "Song length"), and say so.
- A singing villain gets one short section with a male voice described by mood ("deep, slow, menacing"), and Vocal Gender stays unset. With Vocal Gender unset, **every** section header must name the gender (`female aggressive cold rap`, `soft whispered female vocals`, `male voice only, deep, slow`), and Styles says which sections are male ("one female lead sings every section but the Bridge"). Otherwise Suno picks a male voice for the female rap too (song 08 round 1). Even with every header gendered, song 08 round 2 still mixed the voices up; if that happens, set Vocal Gender **Female**, add `male vocals` to Exclude, and let the male character appear only as a `*sound effect*` or be quoted by a female voice.

Done when: every row has a lead, a delivery, an arrangement cue and planned words; every present character has a verse, a decisive moment, a chorus line and at least two-thirds of the leader's planned airtime; the map fits the length budget.

## 3. Write the lyrics

Write section by section from the map:

- **Headers:** copy the character's delivery tag from her file and append one arrangement cue: `[Verse 2: soft whispered vocals, calm, intimate, mysterious, music box only]`. Number verses. Describe the intro (`[Intro: 4 bars, …]`), end with `[Final Chorus]` → `[Outro: …]` → `[End]`.
- **Line lengths per delivery** (`reference/suno.md`, "Line length"): Peggy's rap 10–12 even syllables, hyphen flow, ALL CAPS only for her climax hate; Sora 2–6 words per line, spoken call-outs ("Pull left. Now."); Soulmayhem and the chorus 6–8 syllables ending on open vowels she can hold.
- **The hook:** one short, title-worthy line, repeated. The chorus carries all present characters and no new story.
- **Real material:** use only abilities each character has at her current level, the character traits from her file (not class tropes), and boss yells verbatim from `research.md`.
- **Concrete images over declarations.** One clear image per line beats a pile of fantasy words. At most one lazy rhyme pair; break at least one expected rhyme.
- **Marks:** `(backing vocals)` max one or two per line; inline one-word ad-libs `[hey!]` 2–3 per verse, since v6 adds none itself; `*sound effect*` for sounds that shouldn't be sung.
- Unnamed group members stay nameless unless the user named them.

Done when: every section of the map is written.

## 4. Check

Run every check and fix before showing anything:

1. **Balance:** for each present character, point to her verse, her decisive line and her chorus line, and count her actual words per section (`wc -w`). Each one holds at least two-thirds of the leader's airtime (step 2); if not, rework the map, not just the lines. Also check who *tells* each character's story: her own beats belong in her own sections, not in another character's verse. Since one voice sings everything, the *words* must say who is speaking: each character's sections use her own I-voice, things only she has (her pet, her race, her class, her profession), and name the other one at least once; the chorus names every present character. Shared journeys get "we" lines in both voices. (Song 02 feedback: "everything sounded like Peggy", and a profession of one sounded like the whole party's.)
2. **Length:** measure the lyrics block (`wc -m`): 1,800–2,200 chars is the target, 3,000 the hard stop.
3. **Lines:** read each section aloud in its delivery. Lines in the same position stay within ±2 syllables; whisper lines are short; chorus lines end on open vowels.
4. **Headers:** each one has a delivery and an arrangement cue, 2–4 short cues, nothing that could be sung. Words like "distorted", "gravelly", "raspy", "lo-fi" stay away from vocal cues.
5. **Facts:** every ability fits the level; every yell matches `research.md`.
6. **Proofread** for typos: the user pastes as-is.
7. **No repeats across songs** (user, Dec 2026): no line and no 3-word phrase may come from an earlier song's lyrics. Compare against every `songs/*/song.md` lyrics block (a 3-word n-gram check); ability and place names alone don't count, but rephrase the line around them. Also avoid recurring **formulas**, even in new words: a self-introduction ("I'm Sora"), the Skyborne "look up" motif, the "Leonty + verb" line (leads, pounces, prowls), any image or call-out already used in two songs. Grep the earlier lyrics for each character's name and her pet's name and read those lines.

Done when: all seven pass.

## 5. Styles and settings

**Styles**, as sentences in this order, 250–450 characters:

1. Genre, BPM, and the dynamic shape (where it's hushed, where it opens up), taken from the chosen `sound.md` option.
2. The voice: `One female lead: cold, clipped, aggressive rap on the hard verses; hushed, close-mic whisper over sparse instruments on the quiet verses; confident, soaring, triumphant chorus.` Drop the delivery of an absent character only if no section uses it. Add the villain's voice if one sings.
3. Instruments, each with its job.
4. `Lead vocal dry and upfront, clean polished mix.`

**Exclude Styles:** 3–5 short nouns: the sounds this genre tends to drift into, plus `distorted vocals, lo-fi` when room allows.

**More Options:** the "Our setting" column in `reference/suno.md`, adjusted for this song (Vocal Gender unset if a villain sings).

Done when: Styles is under 450 characters, Exclude has at most 5 items, and every More Options row has a value.

## 6. Deliver

Write `songs/NN-slug/song.md` in the format of `songs/05-three-against-the-light/song.md`: title, the run story, lyrics in a code block, Styles, Exclude Styles, More Options. Add a short **Generation plan**: model v6 with **Max Mode on from the first generation** (the user's standing choice: most songs land in one shot), never Replace Section (the user finds it bad): weak parts get new lyrics or headers and a new Cover of the best take; Remaster → Subtle if vocals are crunchy, or a Max Mode Cover at Audio Influence 85% of a good take that needs polish. When generating through the Suno MCP, pass `max_mode: true` on the first call; this standing instruction counts as the user asking for Max Mode.

Show the same content in chat, followed by the balance check from step 4 in one line per character, with her word count.

Done when: `song.md` exists and the user has the paste-ready text. After the user listens, step 4 of `CLAUDE.md` (feedback) takes over.
