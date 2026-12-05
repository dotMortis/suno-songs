# Suno Songs: WoW Forever party

Songs generated with Suno about our three-player party in **World of Warcraft: Forever** (Blizzard's official "Classic+" realm, launched Nov 2026). Each song tells the story of the party clearing a dungeon/raid/zone. The party is the main character; the content is real game lore.

## Layout

- `STORY.md`: the adventure in chronological order: finished songs (with Suno links) and planned chapters. All finished songs go in the [WoW Forever playlist](https://suno.com/playlist/6b1c862e-dcaa-419c-9d35-88475afb1157). Check it before a new song (where are we in the story?) and update it after a song is accepted.
- `.claude/skills/`: `story-point` (plan a new chapter), `lore-research`, `genre-research`, `write-song` (lyrics, Styles, settings), `cover-art` (the song's cover image).
- `characters/`: one file per party member: who they are, current level, look, armory link, abilities, lyric hooks. **Read all three before writing any lyrics.**
- `reference/suno.md`: Suno rules: field limits, Styles, lyric marks, line lengths, settings, generating and fixing. Sources in `reference/research/`.
- `reference/wow-forever.md`: facts about the realm and the Skyborne race.
- `playlist/`: the playlist cover (`cover.png`), epic anime key visual in the series look. Edit `cover.tpl.svg`, then `python3 build.py cover.tpl.svg cover.svg` (pulls the boss shapes from songs 04–06) and render.
- `songs/NN-slug/`: one folder per song: `song.md` (paste-ready), `research.md` (lore facts), `sound.md` (genre options, if researched), `feedback.md` (what the user said after listening), `cover.svg` + `cover.png` (the cover).

## Workflow for a new song

### 1. Intake: the chapter

Find the chapter in `STORY.md`. If it isn't there yet, run the `story-point` skill first: it asks the user everything and plans the chapter. If it is there, ask the user only about its *Open* points and the sound choice (if still open), in the same block format the skill uses (step 2 of `story-point`).

Done when: content, levels, story beats, sound and language are all known.

### 2. Research

Check the chapter folder. If `research.md` is missing, run the `lore-research` skill. If the sound is new and `sound.md` is missing, run the `genre-research` skill. Run them as parallel background agents *before* writing (the user wants this).

Done when: every boss has at least one mechanic + one quote or vivid detail.

### 3. Write and deliver

Run the `write-song` skill. It holds the song-writing rules: one lead voice with three deliveries, equal spotlight, line lengths, Styles, settings, and the `song.md` format.

Done when: `songs/NN-slug/song.md` exists and the user has the paste-ready text.

### 4. After listening

Record the user's feedback in `songs/NN-slug/feedback.md`. Fold lasting lessons into the `write-song` skill, `reference/suno.md` or the character files so the next song benefits.

Once the song is accepted, run the `cover-art` skill for its cover.
