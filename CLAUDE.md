# Suno Songs: WoW Forever party

Songs generated with Suno about our three-player party in **World of Warcraft: Forever** (Blizzard's official "Classic+" realm, launched Nov 2026). Each song tells the story of the party clearing a dungeon/raid/zone. The party is the main character; the content is real game lore.

## Layout

- `characters/`: one file per party member: who they are, current level, abilities, lyric hooks. **Read all three before writing any lyrics.**
- `reference/suno.md`: Suno format, tags, field limits, More Options settings. Read before writing the paste-ready output.
- `reference/wow-forever.md`: facts about the realm and the Skyborne race.
- `songs/NN-slug/`: one folder per song: `song.md` (paste-ready), `research.md` (lore facts used), `feedback.md` (what the user said after listening).

## Workflow for a new song

### 1. Intake: ask the user

Ask everything below in one go (AskUserQuestion or a single message). Skip anything already answered.

1. **Content**: which dungeon/raid/zone/event? Classic or revamped version?
2. **Party**: same three characters? Current **levels** (update `characters/*.md`)? Any new gear, pets, spells, titles, funny moments from the actual run?
3. **Real run moments**: did something memorable happen (wipe, clutch heal, ninja loot, pet died)? Real moments make the best lines.
4. **Sound**: same style blend as last time, or a new one? Which artists/songs as reference? (Artist names are translated into descriptors; Suno ignores names.)
5. **Lead vocal**: female / male / duet? Screams yes/no?
6. **Mood**: epic, funny, dark, drinking song?
7. **Language**: English, German, or mixed?
8. **Spotlight**: anyone who should get the spotlight this time?

Done when: content, levels, style, vocals and language are all known.

### 2. Research: send agents first

Launch research agents in parallel *before* writing (the user wants this):
- **Lore agent**: bosses in order, mechanics, exact yells/quotes, notable drops, trash mobs, locations, backstory, sensory details. Sources: warcraft.wiki.gg, wowhead.
- **Forever agent** (only if relevant): anything Forever changed about that content (new bosses, level ranges, new races/classes).
- **Music agent** (only if the style is new): per-artist tempo, instruments, vocal delivery, converted into Suno tags.

Save findings to `songs/NN-slug/research.md`. Done when: every boss has at least one mechanic + one quote or vivid detail.

### 3. Write

- First a short **run story** (one bullet per boss), then lyrics.
- **Equal spotlight is the rule.** Every character gets: their own verse, at least one *decisive* boss moment where their skill wins the fight, and a line in the chorus. Check the balance before you show anything. (Song 01 feedback: Sora was too much in the background.)
- Only use abilities the character actually has at their current level (see character file). Weave in real boss yells.
- Use the character traits from `characters/*.md`, not generic class tropes.
- Each party member sings in **her own voice** (Voice row in `characters/*.md`), like a dark K-pop girl group: Peggy = husky deadpan rap, Sora = airy ethereal soprano, Soulmayhem = powerful belting main vocal. Tag each verse with that voice; use all three in harmony for one hook. (Song 02 feedback.)
- Avoid "distorted"/"gravelly" near vocal tags; see "Vocal clarity" in `reference/suno.md`.
- Random group members (e.g. a druid tank or rogue) stay nameless side characters unless the user names them.

Done when: the balance check passes and the lyrics fit the limits in `reference/suno.md`.

### 4. Deliver

Write `songs/NN-slug/song.md` in the format of `songs/01-down-in-the-deadmines/song.md`: title, story, lyrics in a code block, Styles, Exclude Styles, More Options values. Show the same content to the user in chat. Proofread the lyrics for typos before you hand them over, because the user pastes them as-is.

### 5. After listening

Record the user's feedback in `songs/NN-slug/feedback.md`. Fold lasting lessons into this file or into the character files so the next song benefits.
