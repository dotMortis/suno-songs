# Sound: The Forever Journey

Researched Dec 2026. No reference artists; the user suggested "something chill (lo-fi, folk, tavern acoustic)". Options picked for the mood: a warm, laid-back adventure (questing, campfires, crafting, snowy Dun Morogh, Loch Modan, a first dungeon that goes fine), with a short ominous turn at the end toward the Deadmines ("where the real fun began").

**Arc:** song 01 is hard techno at 150 BPM; songs 03–05 are pirate shanty (6/8, accordion, fiddle). This chapter sits between them as the calm before the storm: the slowest, softest song of the series so far. All three options end with the same trick: the beat drops out, the key turns minor, and the last bars hint at the shanty (a slow 6/8 sway, a lone accordion or a ship's bell) so song 03 feels like the payoff.

## Vocal setup for this chapter

- **Peggy** (aggressive cold rap): the hardest delivery to place in a cozy song. Chill genres make her rap sound *deadpan* rather than angry, which suits a gnome warlock who is bored by peaceful questing. Keep her lines short and clipped; a soft beat under her keeps the rap on the grid (pure folk without drums makes rap thin and Suno tends to sing it).
- **Sora** (soft whisper): native to every option here. Quiet genres are where the whisper works best (`reference/suno.md`: short lines, sparse arrangement in the header, "hushed" in Styles).
- **Soulmayhem** (soaring): at most one line at the very end, like the defiant hook in song 06. The Styles below mention "one short soaring line at the end" so Suno saves it; the header should be `[Outro: confident soaring vocals, triumphant, warm, effortless, …]`. Without that, drop the sentence from Styles.
- **Vocal clarity:** the user disliked smeared vocals (song 04). The word "lo-fi" stays **out of Styles** in every option and goes into Exclude Styles; the lo-fi feel is described by its parts instead (warm Rhodes, soft drums, slow tempo). Every option keeps the arrangement to 3–4 instruments.

---

## Option A: Acoustic folk-hop, campfire (recommended)

Why it fits: a fingerpicked guitar loop over a soft hip-hop beat. It sounds like a campfire and a tavern (the folk side the user asked for) but has the beat Peggy's rap needs, and it drops cleanly to guitar alone for Sora's whispers. It is the most even fit for both voices and the clearest contrast to both the techno before it and the shanty after it.

**Ingredients**
- Tempo: 85–90 BPM, 4/4, relaxed swing on the hats.
- Instruments: fingerpicked acoustic guitar loop (the whole song lives on it), soft boom bap drums (only under rap and chorus), upright bass, hand claps on the chorus. Optional texture: a crackling campfire as `*fire crackles*` in the intro.
- Production: dry, close, warm; drums low in the mix so the voice sits on top.
- Structure: [Intro: 4 bars, acoustic guitar only, *fire crackles*] → [Verse 1: Sora whisper, guitar only] snow in Dun Morogh → [Chorus: hand claps, drums enter] → [Verse 2: Peggy rap, boom bap drums] questing, Loch Modan, crafting → [Chorus] → [Verse 3] first dungeon, easy → [Final Chorus] → [Break: drums stop] → [Outro: minor key, slow 6/8 sway, lone accordion] the Deadmines teaser, one soaring line → [End].

**Styles**
```
Cozy acoustic folk-hop, 88 BPM: warm and laid-back campfire verses, a singalong chorus, then a hushed minor-key turn at the very end. One female lead: cold, clipped rap on the hard verses; hushed, close-mic whisper over bare guitar on the quiet verses; one short soaring line at the end. Fingerpicked acoustic guitar loop, soft boom bap drums under rap, upright bass, warm hand claps on the chorus. Lead vocal dry and upfront, clean polished mix.
```

**Exclude Styles**
```
lo-fi, distorted vocals, trap hi-hats, EDM, country
```

**Risk**: Suno turns the guitar into a twangy country/pop-country strum, or sings Peggy's verses. Fix: `country` is in Exclude; put `aggressive cold rap, spat-out, boom bap drums` in her header and keep her lines at 10–12 even syllables. The minor-key outro may not happen in one go; if it doesn't, generate the song without it and **Extend** from the last chorus with `[Outro: minor key, slow 6/8 sway, lone accordion]`.

---

**Listen to (real songs):**
- Everlast, "What It's Like" (1998): rap and talk-singing over an acoustic guitar loop and a slow hip-hop beat. Closest to the whole idea.
- G. Love & Special Sauce, "Cold Beverage" (1994): laid-back, sunny acoustic hip-hop; the campfire swing.
- Gym Class Heroes, "Cupid's Chokehold" (2005): acoustic guitar with a catchy singalong chorus; the warm chorus feel.

## Option B: Celtic tavern folk, fireside

Why it fits: the dwarven sound of Ironforge and Dun Morogh (WoW's own zone music for the dwarves is Celtic-flavoured), a tavern singalong for the cozy middle, and a 6/8 sway that flows straight into the shanty of song 03. The strongest link in the arc: the outro only has to slow down and go minor to become the Deadmines.

**Ingredients**
- Tempo: 95–105 BPM, 6/8 sway (a gentler cousin of the shanty swing).
- Instruments: acoustic guitar and bodhrán (frame drum) as the drive, tin whistle for the melody, mandolin on the chorus. **No fiddle or accordion** until the outro, so it doesn't turn into a shanty too early.
- Production: warm room sound, few layers, dry vocal.
- Structure: [Intro: 4 bars, tin whistle and guitar] → [Verse 1: Sora whisper, lone guitar] → [Chorus: stomping singalong, bodhran] → [Verse 2: Peggy, rhythmic spoken rap, bodhran only] → [Chorus] → [Verse 3] → [Final Chorus] → [Outro: minor key, slower, accordion enters] → [End].

**Styles**
```
Warm Celtic tavern folk, 100 BPM in a gentle 6/8 sway: cozy, fireside verses, a stomping singalong chorus, a quiet minor-key ending. One female lead: cold, clipped, rhythmic spoken rap on the hard verses; hushed, close-mic whisper over lone guitar on the quiet verses; one short soaring line at the end. Acoustic guitar and bodhran drive, tin whistle melody, mandolin on the chorus. Lead vocal dry and upfront, clean polished mix.
```

**Exclude Styles**
```
lo-fi, distorted vocals, sea shanty, bagpipes, country
```

**Risk**: closest to the shanty trilogy, so songs 02–05 could blur into one sound, and Suno may add fiddle and gang vocals and make a shanty anyway (that's why `sea shanty` is excluded). Rap over 6/8 folk is the weakest fit for Peggy: it may come out sung or off the grid. Fix: call it "rhythmic spoken rap" (already in Styles), keep her lines short and clipped, `bodhran only` in her header. If it still sings, give her a spoken-word verse instead.

---

**Listen to (real songs):**
- Loreena McKennitt, "The Mummers' Dance" (1997): Celtic drums and a whistle-like melody; the fireside atmosphere.
- Malukah, "The Dragonborn Comes" (Skyrim bard song cover): the in-game tavern-bard feel, close to Ironforge's taverns.
- The Dubliners, "The Rocky Road to Dublin": a fast Celtic jig with a stomping singalong; a livelier version of the B chorus.

None of these has rap in it; that is the weak point of this option.

## Option C: Jazzy chillhop, snowed-in

Why it fits: the "lo-fi beats to study to" feel the user named, made clean: warm Rhodes, soft boom bap, slow and snug, like sitting out a Dun Morogh snowstorm in a Kharanos inn. Rap sits most naturally here (chillhop *is* hip-hop), and the whisper over Rhodes alone is very intimate. Furthest from both neighbours, so the techno → chill → shanty arc has the biggest contrasts.

**Ingredients**
- Tempo: 80–85 BPM, 4/4, swung drums.
- Instruments: warm Rhodes / electric piano chords, soft boom bap drums, round upright bass, sleigh bells as a winter texture (one job: the snow). No vinyl crackle, no tape hiss (those are the lo-fi smear).
- Production: crisp, dry, upfront vocal over a soft bed; the "chill" comes from tempo and chords, not from muffling.
- Structure: [Intro: 4 bars, Rhodes only, *snow wind*] → [Verse 1: Sora whisper, Rhodes only] → [Chorus: drums enter] → [Verse 2: Peggy rap, boom bap drums, bass] → [Chorus] → [Verse 3] → [Final Chorus] → [Break: tape stop] → [Outro: dark minor key, ship's bell, slow 6/8] → [End].

**Styles**
```
Mellow jazzy chillhop, 82 BPM: relaxed, snug, wintry verses, a warm hook, a sudden dark minor-key drop at the end. One female lead: cold, clipped, aggressive rap on the hard verses; hushed, close-mic whisper over Rhodes only on the quiet verses; one short soaring line at the end. Warm Rhodes chords, soft boom bap drums, round upright bass, gentle sleigh bells. Lead vocal dry, crisp and upfront, clean modern mix.
```

**Exclude Styles**
```
lo-fi, vinyl crackle, distorted vocals, muffled vocals, trap
```

**Risk**: the biggest vocal-clarity risk of the three: chillhop is so tied to lo-fi production that Suno may filter or soften the voice anyway, and Peggy can sound sleepy instead of cold. Fix: "dry, crisp and upfront" vocal in Styles, the lo-fi textures excluded, Weirdness ≤ 30%. If the vocal is still smeared, drop the sleigh bells (density first, `reference/suno.md`) before changing anything else. The jazzy piano can also make the ending too gentle; tag the outro `dark minor key` and keep its lines short.

---

**Listen to (real songs):**
- Nujabes feat. Cise Starr & Akin, "Feather" (2005): calm rap over jazzy piano and a soft boom bap beat; the core of option C.
- Noname, "Diddy Bop" (2016): a soft female voice half-rapping over warm keys; closest to how Sora's whispered parts could sound.
- A Tribe Called Quest, "Electric Relaxation" (1993): mellow keys and a lazy groove; the snowed-in, by-the-fire mood.

## More Options (all three)

- Model: v6 (v6-mini for a cheap structure draft).
- Vocal Gender: **Female** (no villain sings in this chapter).
- Weirdness: 30%. Style Influence: 80% (85% for B if it drifts into a shanty).
- Variety 0, My Taste Off, Duration Auto (longer if the rap verses rush).
- Max Mode: Off for tests, On for the final take (it helps the cozy-to-ominous turn at the end).
