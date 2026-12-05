---
name: story-point
description: Plan a new chapter (story point) of the WoW Forever adventure in STORY.md, ready for a song later. Use when the user wants to add, plan or sketch the next part of the story.
---

# Story point

Turn one part of the adventure into a planned chapter in `STORY.md`, with enough facts that a song can be written from it later without asking again.

## 1. Get your bearings

Read `STORY.md`, all three `characters/*.md` files and the `song.md` of the latest chapter. Note: the next chapter number, current levels, the last place the party was, the last sound.

Done when: you can pre-fill a recommended answer for every question in step 2.

## 2. Ask the questions

Post the questions as a plain chat message, in the user's language. Base every 💡 on step 1 (levels from the character files, a level-fitting next dungeon, the last chapter's sound). Skip a question the user already answered. Then stop and wait.

The chat renders in a terminal, so wrapped lines, `>` quotes and numbered lists come out as a wall of text. Format it like this:

- **Known so far** first: at most 6 short bullets of what the user already told you. No paragraph retelling their message.
- **One block per question**, blank line between blocks: a bold header line `**N. <icon> <Topic>**`, then two bullets: `❓` the question, `💡` your recommendation.
- **Short lines.** One question per block, no more than ~80 characters per bullet. If a topic needs two questions, ask the more important one; put the other in the 💡 as an assumption the user can correct.
- **No** `1.` list syntax, no `>` quotes, no tables. Renumber after skipping, so numbers stay 1, 2, 3…
- **Close** with one line: `Answer by number (e.g. "3: 20/20, 5: ok"). "ok" takes the 💡.`

```
**Known so far**
- Duskwood, Peggy + Sora only, Stormwind → Darkshire
- Spider ambush, Stitches out of the fog, guard cut down

**1. 🗺️ Place**
- ❓ Dungeon, raid, zone, city or event? Classic or new in Forever?
- 💡 Shadowfang Keep (classic), fits level 19–22

**2. ⏳ Story position**
- ❓ Right after chapter <N>? One song or a multi-part arc?
- 💡 Chapter 5, one song

**3. 📈 Levels**
- ❓ Peggy / Sora / Soulmayhem at that point?
- 💡 <current levels from the character files>

**4. 🎒 What's new**
- ❓ New spells, pets, gear, mounts, titles since the last chapter?
- 💡 <e.g. Peggy's Succubus at 20, Sora's Freezing Trap>

**5. 👥 Group**
- ❓ Who else was there: random players, NPC allies, other players?
- 💡 Just the three of us

**6. ⚔️ What happened**
- ❓ Wipes, deaths, clutch moments, loot drama, PvP? Or invent it later?
- 💡 <e.g. Peggy pulled the whole courtyard; Soulmayhem healed through>

**7. 🎭 Point of view**
- ❓ The party, the enemy, a narrator, or one character?
- 💡 The party

**8. 🌟 Spotlight**
- ❓ Equal for all three, or does someone carry this chapter?
- 💡 Equal

**9. 🎨 Mood**
- ❓ Epic, dark, funny, drinking song, sad, triumphant?
- 💡 <mood that fits the place>

**10. 🎵 Sound**
- ❓ Same as last time, a new genre (reference artists?), or research it?
- 💡 Let the research suggest 2–3 options

**11. 🗣️ Language**
- ❓ English, German or mixed?
- 💡 English

**12. 🏷️ Working title**
- ❓ Any idea, or should I suggest one?
- 💡 <a title suggestion>

Answer by number (e.g. "3: 20/20, 5: ok"). "ok" takes the 💡.
```

Done when: the user replied. Answers to place, story position, levels and sound are required ("ok" counts); ask again only for those if missing. Mark every other unanswered question as *open*.

## 3. Research

Pick the chapter folder `songs/NN-slug/` (NN = chapter number, slug from the working title) and create it. Then launch two background agents in one message, each told to invoke a skill and given everything it needs:

- **Lore**: invoke the `lore-research` skill. Pass: content, levels, chapter folder, and the user's facts from answers 4–6.
- **Sound**: invoke the `genre-research` skill. Pass: chapter folder, mood, point of view, the user's sound answer and reference artists, and a one-line summary of the chapters before and after this one in the arc. Skip it if the user chose "same as last chapter".

Wait for both. Done when: `research.md` (and `sound.md`, unless skipped) exist in the chapter folder.

## 4. Write the chapter

Add the chapter to `STORY.md`: a table row with status `📝 planned` and the folder, and a section in chronological position:

```
## N. <Working title> *(planned)*

**Content:** <place> · **Level:** <levels> · **Folder:** `songs/NN-slug/` · **Mood:** <mood> · **POV:** <pov> · **Language:** <language>

**Story**
- <one bullet per beat / boss, in order>

**Spotlight**
- Peggy: <her decisive moment>
- Sora: <her decisive moment>
- Soulmayhem: <her decisive moment>

**Area flavour:** <3–5 side facts from research.md the song can drop in>

**Sound:** <chosen option from sound.md, or "open: see sound.md">

**Open:** <open questions, or "none">
```

Build the beats from the user's real moments first, then from research. Every character gets a decisive moment that fits her abilities at that level (the spotlight rule in the `write-song` skill), unless the user asked for a different spotlight.

Done when: the section is in `STORY.md`, every character has a decisive moment, and every *open* question is listed.

## 5. Hand over

Show the user the new section and the sound options (if any), each with its example links from `sound.md` so they can listen before choosing. Ask them to pick a sound and fill the open points. Fold their answers into `STORY.md`.
