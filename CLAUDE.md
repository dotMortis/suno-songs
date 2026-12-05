# Suno Songs: WoW Forever party

Songs generated with Suno about our three-player party in **World of Warcraft: Forever** (Blizzard's official "Classic+" realm, launched Nov 2026). Each song tells the story of the party clearing a dungeon/raid/zone. The party is the main character; the content is real game lore.

## Layout

- `STORY.md`: the adventure in chronological order: finished songs (with Suno links) and planned chapters. Check it before a new song (where are we in the story?) and update it after a song is accepted.
- `.claude/skills/`: `story-point` (plan a new chapter), `lore-research`, `genre-research`.
- `characters/`: one file per party member: who they are, current level, abilities, lyric hooks. **Read all three before writing any lyrics.**
- `reference/suno.md`: Suno format, tags, field limits, More Options settings. Read before writing the paste-ready output.
- `reference/wow-forever.md`: facts about the realm and the Skyborne race.
- `songs/NN-slug/`: one folder per song: `song.md` (paste-ready), `research.md` (lore facts), `sound.md` (genre options, if researched), `feedback.md` (what the user said after listening).

## Workflow for a new song

### 1. Intake: the chapter

Find the chapter in `STORY.md`. If it isn't there yet, run the `story-point` skill first: it asks the user everything and plans the chapter. If it is there, ask the user only about its *Open* points and the sound choice (if still open), in the same block format the skill uses (step 2 of `story-point`).

Done when: content, levels, story beats, sound and language are all known.

### 2. Research

Check the chapter folder. If `research.md` is missing, run the `lore-research` skill. If the sound is new and `sound.md` is missing, run the `genre-research` skill. Run them as parallel background agents *before* writing (the user wants this).

Done when: every boss has at least one mechanic + one quote or vivid detail.

### 3. Write

- First a short **run story** (one bullet per boss), then lyrics.
- **Equal spotlight is the rule.** Every character gets: their own verse, at least one *decisive* boss moment where their skill wins the fight, and a line in the chorus. Check the balance before you show anything. (Song 03 feedback: Sora was too much in the background.)
- Only use abilities the character actually has at their current level (see character file). Weave in real boss yells.
- Use the character traits from `characters/*.md`, not generic class tropes.
- **One lead voice, three deliveries.** The whole party is sung by one female lead; the characters differ by *emphasis*, not by pitch or timbre (Suno follows mood/delivery words far better than "high/low voice" words, and separate voices kept blending anyway). Delivery row in `characters/*.md`: Peggy = aggressive, cold rap; Sora = soft, whispered, calm; Soulmayhem = confident, soaring, triumphant. Copy each tag exactly, switch delivery only at section breaks, and let the arrangement follow it (sparse/hard under Peggy, quiet under Sora, full band under Soulmayhem). One hook for all three together. (Song 02 feedback; changed Dec 2026 at the user's request.)
- Styles: `female lead vocals, dynamic emotional delivery, aggressive rap verses, soft whispered verses, soaring anthemic chorus, clear upfront vocals` plus the genre. More Options: Vocal Gender **Female** (unset if a male villain sings), Weirdness ≤ 35%. `reference/distinct-voices.md` has background and the multi-voice options in case the user wants them later.
- Avoid "distorted"/"gravelly" near vocal tags; see "Vocal clarity" in `reference/suno.md`.
- Random group members (e.g. a druid tank or rogue) stay nameless side characters unless the user names them.

Done when: the balance check passes and the lyrics fit the limits in `reference/suno.md`.

### 4. Deliver

Write `songs/NN-slug/song.md` in the format of `songs/03-heave-ho-vancleef/song.md`: title, story, lyrics in a code block, Styles, Exclude Styles, More Options values. Show the same content to the user in chat. Proofread the lyrics for typos before you hand them over, because the user pastes them as-is.

### 5. After listening

Record the user's feedback in `songs/NN-slug/feedback.md`. Fold lasting lessons into this file or into the character files so the next song benefits.
