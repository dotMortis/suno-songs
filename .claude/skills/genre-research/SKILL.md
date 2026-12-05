---
name: genre-research
description: Find and describe music genres that fit a story chapter, translated into Suno styles. Use when a chapter or song needs a new sound or the user names reference artists.
---

# Genre research

Suggest a sound for one chapter that fits its story and still works with the party's vocal setup.

**Input** (ask the caller if missing): the chapter folder `songs/NN-slug/`, mood, point of view, the user's reference artists or songs (if any), and where the chapter sits in the arc.

## 1. Read first

`reference/suno.md`, steps 2 and 5 of the `write-song` skill (deliveries and the Styles format), and the Styles of earlier songs in `songs/*/song.md` and `songs/*/feedback.md`, to see what the user already liked or rejected.

## 2. Research

If the user named artists or songs, look up each one: genre, tempo, key instruments, vocal delivery, song structure. Otherwise, find genres that match the mood and the place (e.g. a haunted keep, a jungle cave, a pirate cove). In both cases, check how each option carries the three fixed deliveries: Peggy's aggressive cold rap, Sora's soft whisper, Soulmayhem's soaring chorus.

Done when: you have 2–3 options that differ clearly from each other, each with a reason it fits this chapter.

## 3. Write

Save to `songs/NN-slug/sound.md`. For each option:

- **Name** and one line on why it fits the story (and the arc, if multi-part).
- **Ingredients**: tempo, meter, instruments, production, structure ideas (intro, breakdown, key change).
- **Styles**: a paste-ready Suno Styles string in a code block, in the sentence format of `write-song` step 5 (250–450 characters, artist names translated into descriptors).
- **Exclude Styles**: paste-ready, including the vocal-clarity excludes from `reference/suno.md`.
- **Risk**: what might go wrong in Suno (e.g. dense mix muddies vocals) and the fix.

Mark your recommended option. Report back: the file path and a one-line summary per option.
