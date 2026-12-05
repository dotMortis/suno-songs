# Suno community practice: what experienced creators do (researched 2026-12-05)

Scope: how experienced Suno creators write, prompt and produce, compared against `reference/suno.md` and `CLAUDE.md`.

## How to read this

- **Source quality is mixed.** Reddit itself couldn't be fetched (old.reddit blocked, search doesn't index it well), so r/SunoAI tips arrive second-hand through compilations. Most v6 material comes from blogs run by tool vendors (Undetectr, HookGenius, Roo's newsletter, Replayed Studio, Jack Righteous). They still collect user reports and sometimes count real prompts, but they have an interest in selling tools.
- **Suno has published no v6 tag list.** Every bracket-tag claim is community lore.
- **All models before v6 were retired on 2026-09-09** ([Jack Righteous](https://jackrighteous.com/en-us/blogs/guides-using-suno-ai-music-creation/song-editor-in-suno-v5-workflow), [Heho](https://heho.ai/blog/suno-v6-what-changed-for-lyrics)). Tips marked v5/v5.5 are unverified on v6.
- **Agreement labels:** **Consensus** = 3 or more independent sources. **Several** = 2. **One** = a single source.

### Creators with a proven track record

They say little about technique:

- **Oliver McCann ("imoliver")**: signed to Hallwood after "Stone" passed 3M streams on Suno. He writes every lyric himself ("AI lyrics tend to come out quite cliche") and makes **up to 100 versions** of a song before he is satisfied. Sources: [AP via Washington Times](https://www.washingtontimes.com/news/2025/aug/31/success-ai-music-creators-sparks-debate-future-music-industry/), [Daring Creatives](https://www.thedaringcreatives.com/creator-stories/imoliver-suno-songwriter/).
- **Telisha Jones ("Xania Monet")**: charted on Billboard and signed a $3M deal. Her lyrics are 100% her own poems. Her style prompt is short and plain ("slow tempo, R&B, deep female soulful vocals, light guitar, heavy drums"), and she refreshes many times until a take lands. Source: [Stereogum](https://stereogum.com/2476547/creator-of-billboard-charting-ai-artist-xania-monet-reveals-herself-i-look-at-her-as-a-real-person/news).
- **What they have in common:** human-written lyrics, simple prompts, and heavy selection from many takes. Neither describes tag tricks.
- **u/Grenar's "Dirty Tricks" series** (r/AiPizza and r/SunoAI, v5/v5.5) is the most widely cited community technique series. A digest is in [mttkllr/suno-field-guide](https://github.com/mttkllr/suno-field-guide).

---

## 1. Settings: contradictions with our files

| Setting | Our files | Community / Suno | Agreement |
|---|---|---|---|
| **Variety** | `suno.md`: "Normal" | Suno's v6 FAQ (as quoted): Variety works "by adjusting and updating your style prompts. If you'd like to retain full control of your style tags, reduce the Variety slider to 0." At Normal, v6 rewrites our carefully written Styles before generating. | **Consensus.** Suno FAQ quoted by [Blake Crosley](https://blakecrosley.com/guides/suno), [Replayed Studio](https://replayedstudio.com/blog/why-suno-v6-sounds-different/), [Roo](https://roo.beehiiv.com/p/how-to-prompt-suno-v6), [Undetectr](https://undetectr.com/blog/suno-v6-changing-your-prompt). **Change to 0.** |
| **Weirdness** | `CLAUDE.md`: ≤35%. `suno.md`: 40–50% for fusions, ~35% if messy. Our own files disagree. | Suno: 50% = "normal expected result". Featured v6 songs that moved it: median 48%. v6 advice: 30–50 for detailed prompts. For clean vocals or covers: 10–30. | **Several.** [Undetectr featured-98](https://undetectr.com/blog/suno-v6-mastering-prompts), [Roo](https://roo.beehiiv.com/p/how-to-prompt-suno-v6), [field guide](https://github.com/mttkllr/suno-field-guide). Our ≤35 is defensible for clarity. Pick one number and fix `suno.md` to match. |
| **Style Influence** | 75–80%, ~85% on drift | Featured v6 median 72%. Album-consistency guides: ~70%. Rushed/flat vocal fix threads: 80–95%. | **Several.** Ours sits in range. No change needed. |
| **Max Mode** | "costs 2× credits"; On for the final take | Sources say only "extra credits"; none confirms 2×. Only 4 of 95 featured v6 songs used it. It helps a voice that **degrades late** in the song. It does **not** fix a vocal that is muffled from bar 1. | **Several.** [Undetectr vocals](https://undetectr.com/blog/suno-v6-vocal-prompts), [Undetectr muffled](https://undetectr.com/blog/suno-v6-muffled-vocals). **Verify the 2× figure in the UI.** |
| **Model** | not mentioned | Three models: **v6** (paid; most predictable, best for consistent voice switching), **v6-wild** (more character, roughly half unusable in busy genres; several users say it suits metal better), **v6-mini** (free; for lyric and structure drafts). | **Consensus.** [Replayed](https://replayedstudio.com/blog/why-suno-v6-sounds-different/), [Undetectr reactions](https://undetectr.com/blog/suno-v6-reactions), [mysoniq](https://www.mysoniq.com/blog/how-to-make-a-duet-in-suno). Add to `suno.md`. |
| **Magic wand** (style expander) | not mentioned | It rewrites your style text. Skip it if you want your exact words. | One ([popularaitools](https://popularaitools.ai/blog/suno-v6-variety-style-influence-weirdness-2026)) |

- **Slider discipline (Suno team, v5):** "Tweak one slider at a time; don't jump above 50% immediately" ([field guide](https://github.com/mttkllr/suno-field-guide)). We already change one slider at a time.
- **For a song series:** keep the sliders identical across songs. Album guides say changing sliders between songs is the fastest way to lose a consistent voice ([songsmith](https://songsmith.studio/blog/suno-album-cohesion-cheat-sheet), [Sean Kim](https://blog.imseankim.com/suno-ai-personas-december-2025-vocal-consistency-update/)).

---

## 2. Styles prompt (v6)

### Length and format

- **Length:** featured v6 songs use a median of 331 characters (Undetectr, 98 songs) or 385 characters, about 52 words (RareConnections, 54 songs).
- **Format:** 65% of featured prompts are **sentences or semicolon phrases, not comma tag lists**.
- **Content:** 96% name their instruments, 89% describe the vocal, 81% give a tempo or groove, 26% give an exact BPM.
- **Recommended range:** 250–450 characters ([Roo](https://roo.beehiiv.com/p/how-to-prompt-suno-v6)).
- Sources: [RareConnections](https://www.rareconnections.io/suno-prompts), [Undetectr](https://undetectr.com/blog/suno-v6-mastering-prompts). **Several.**
- **Compared with ours:** `suno.md` says "10–15 comma-separated tags". That isn't wrong, but v6 reads prose literally, and Suno says v6 "understands more of the language musicians use".
- **Upgrade:** describe the singer and **how the voice changes by section** in one sentence.
  - Example: `One female lead: cold, clipped, aggressive rap tight to the beat on the hard verses; hushed close-mic whisper over sparse instruments on the quiet verse; open, soaring belt on the chorus. Lead vocal dry and upfront.`
  - This is a better fit for our "one voice, three deliveries" rule than three separate tags.

### Order

- **Genre (+ BPM) first, then the voice, then instruments, each with a job, then a single production line.** Earlier items weigh more.
- Sources: [Roo](https://roo.beehiiv.com/p/how-to-prompt-suno-v6), [MeriaApp/HookGenius](https://github.com/MeriaApp/suno-prompt-guide) ("name the voice near the front, before the instruments"), [Undetectr](https://undetectr.com/blog/suno-v6-vocal-prompts) (vocal clause second, after genre; admitted unproven), [field guide](https://github.com/mttkllr/suno-field-guide). **Consensus** on genre first and the vocal near the front.

### Split the vocal description in two

- **Identity clause:** who sings (range, texture). It stays the same for the whole song.
- **Performance clause:** pace, holds, breath, dynamics. It changes per section.
- Delivery notes placed **only in lyrics** were ignored by v6. Notes placed **only in Styles** gave the right singer with the wrong pacing. **Use both.**
- Source: [Undetectr](https://undetectr.com/blog/suno-v6-vocal-prompts). One source, but it matches Replayed and Roo's "repeat the key Style instruction inside the cue".

### Words to drop or keep

- **Verdict words do nothing.** "professional", "high quality", "masterpiece", "viral" had no effect, and numeric settings ("+12dB", "reverb 90%") backfired. Direction words do work: "bright", "warm analog", "dry", "close-mic'd".
- "polished" is the mix word Suno's own prompt agent uses, always tied to an element, e.g. "wide polished mix, punchy modern drums". Our `clean polished mix` is fine.
- Source: [Undetectr featured-98](https://undetectr.com/blog/suno-v6-mastering-prompts). One source, citing a Lyro test on an older model.

### Vocal placement words

- Only 2 of 261 public prompts specified vocal placement, which Roo links to the wave of muffled-vocal complaints. Add **"lead vocal dry and upfront"** or **"clear forward vocal"**.
- Sources: [Roo](https://roo.beehiiv.com/p/how-to-prompt-suno-v6), [Undetectr muffled](https://undetectr.com/blog/suno-v6-muffled-vocals), [Jack Righteous](https://jackrighteous.com/en-us/blogs/guides-using-suno-ai-music-creation/why-suno-v6-sounds-muffled-fix-before-regenerate). **Consensus.**
- **Compared with ours:** we already have `clear upfront vocals`. Making it "dry and upfront" is a small sharpening.

### Clarity trick

- Adding **"Broadway musical clarity"** to Styles improves diction. u/Grenar rates it high reliability (v5/v5.5).
- Source: [field guide](https://github.com/mttkllr/suno-field-guide). One creator; untested on v6. Worth a single A/B test because lyric intelligibility matters for story songs.

### Exclude Styles

- Keep it to **3–5 short nouns**.
- In live tests, lists of 5 or more items **leaked** the excluded sounds into the output. Never write "no X" in Styles, because v6 may keep only the X.
- Sources: [dadcraftttv KB](https://github.com/dadcraftttv/Suno-Knowledge-Base) (live-tested, small samples), [Roo](https://roo.beehiiv.com/p/how-to-prompt-suno-v6), [BILL JAKE](https://note.com/bill_jake/n/n364a35717cd9?hl=en). **Consensus** on short lists.
- **Compared with ours:** our 4-item list is fine. Don't grow it.

### Arrangement density is the main cause of muffled vocals

- Remove one instrument before rewriting the prompt.
- Measured: v6 has less 2–10 kHz energy than v5.5 in 7 of 7 matched pairs.
- Sources: [Undetectr](https://undetectr.com/blog/suno-v6-muffled-vocals), [Jack Righteous](https://jackrighteous.com/en-us/blogs/guides-using-suno-ai-music-creation/why-suno-v6-sounds-muffled-fix-before-regenerate). **Consensus.**
- **Compared with ours:** matches our "fewer layers" rule.

### Metal and heavy guitars on v6

- **Warning:** they get the harshest reviews of any style. Users say "Distorted guitars sound absolutely awful" and found no prompt fix; the only suggestion is to try v6-wild.
- Sources: [Undetectr reactions](https://undetectr.com/blog/suno-v6-reactions), [MusicRadar/Yahoo](https://tech.yahoo.com/audio/articles/im-cancelling-subscription-suno-users-151754217.html). **Several.**
- Relevant to our shanty-metalcore blend: test v6-wild for it.

---

## 3. Lyrics craft

### Total length

- **Target:** 200–350 words (up to about 500 for rap). Two verses + chorus + bridge is the "sweet spot"; avoid 4–5 verse songs. Don't fill the field: maxed-out lyrics cause repetition, rushing or dropped late sections.
- Sources: [CometAPI/bitwize compilation](https://www.cometapi.com/how-to-instruct-suno-v5-with-lyrics/), [Jack Righteous](https://jackrighteous.com/en-us/blogs/music-creation-process-guide/why-ai-music-ignores-lyrics). **Several** (v5).

### Song duration

- Quality degrades in the **last third of longer v6 songs**, audible from about 2 minutes on busy arrangements. Keep songs **under about 3:30**, or generate the back half separately with Extend.
- Sources: [Heho](https://heho.ai/blog/suno-v6-what-changed-for-lyrics) (Reddit report), [Undetectr](https://undetectr.com/blog/suno-v6-vocal-prompts), [replayedstudio](https://replayedstudio.com/blog/suno-v6-vocals-flat-rushed/). **Consensus.**

**Tension with our rule:** "every character gets their own verse" plus three bosses pushes us past this length. Options:

- Keep verses short: about 8 lines for Peggy's rap, 4–6 short lines for Sora's whisper, 6–8 for Soulmayhem.
- Make the chorus 4 lines and repeat it identically.
- Or plan two generations: the first part, then Extend for the rest.

Our ≤3,000 characters is probably too generous; about 1,800–2,200 is safer.

### Syllables per line

| Line type | Target | Source | Agreement |
|---|---|---|---|
| Sung lines | 6–10 syllables, keeping lines in the same position within ±1–2 | [field guide](https://github.com/mttkllr/suno-field-guide), bitwize (7–9), FIYA (8–10) | **Consensus** |
| v6 ballad verses | 6–8 syllables; "Lines of six to eight syllables get sung; lines of twelve get read." | [Undetectr](https://undetectr.com/blog/suno-v6-vocal-prompts) | One |
| v6 ballad choruses | 4–6 syllables, ending on an **open vowel** (ay/oh/oo/ah) to sustain | [Undetectr](https://undetectr.com/blog/suno-v6-vocal-prompts) | One |
| Rap lines | 10–14 syllables (another page of the same guide says 6–12) | [Undetectr hip-hop](https://undetectr.com/blog/suno-prompts-for-hip-hop) | One (self-contradicting) |

- Jack Righteous (v6) warns against forcing an exact count: natural stress and breath points matter more. Mixing long and short lines in one section breaks the phrasing.
- Rap note: Suno renders "conversational, evenly-metered bars far more cleanly than complex internal-rhyme schemes".

**Application to us:**

- **Peggy (rap):** dense, even lines of 10–12 syllables.
- **Sora (whisper):** very short lines, 2–6 words each. Long lines slide back into singing because "the vocal model can't sustain whisper dynamics across a full phrase" ([acetaggen/hookgenius compilation](https://acetaggen.com/blog/adlibs-screams-stutters-directing-suno-vocal-performance)).
- **Soulmayhem and the chorus:** 6–8 syllables, ending on held open vowels.

### Rushed or flat verses

- **First fix:** remove about a third of the syllables, or split lines at the points where a singer would breathe.
- **Check the generated BPM:** lyrics written for 74 BPM will rush at 130.
- **Commas go mid-line, not at line ends.** End-of-line commas plus line breaks reportedly cause stuttering (BILL JAKE).
- **Experimental:** put `[Silence]` at the end of *every* lyric line, on the same line, as a pause lever. BILL JAKE BEATS calls it "the most effective lever". He is a Japanese beatmaker with ~7k YouTube subscribers, compiling r/SunoAI reports. Stacking a comma with `[Silence]` made the singing faster. One source, unverified; test it on a single song.
- Sources: [Jack Righteous v6](https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/optimize-suno-v6-custom-lyrics-prompt), [BILL JAKE](https://note.com/bill_jake/n/n364a35717cd9?hl=en), [replayedstudio](https://replayedstudio.com/blog/suno-v6-vocals-flat-rushed/).

### Hooks

- One short, title-worthy line, repeated deliberately. Keep new information out of the chorus.
- **Reuse identical chorus text** so the melody repeats. **Number your verses** (`[Verse 1]`, `[Verse 2]`) so each gets its own melody.
- Idioms and common phrases anchor the generation.
- Sources: [Jack Righteous](https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/optimize-suno-v6-custom-lyrics-prompt), [Blake Crosley](https://blakecrosley.com/guides/suno), [field guide](https://github.com/mttkllr/suno-field-guide). **Consensus.**
- **Compared with ours:** check that our songs number their verses.

### Story-song structure

- Verse 1 sets the scene with one concrete image. Verse 2 must add a **new fact or consequence**: if Verse 2 merely retells Verse 1, it comes out sounding the same. The bridge gives a different perspective or choice. The final chorus is "earned".
- Source: [Jack Righteous](https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/optimize-suno-v6-custom-lyrics-prompt). **Several** (replayedstudio repeats it).
- This maps naturally to one boss per verse.

### Lyric quality

- Write the lyrics yourself or edit them heavily; both proven creators insist on this.
- Use concrete sensory detail. Allow at most one lazy rhyme pair, and subvert at least one expected rhyme.
- Use at most one ellipsis per song, and hyphens rather than em dashes.
- Source: [field guide anti-patterns](https://github.com/mttkllr/suno-field-guide).

### Keep prose out of the Lyrics field

- Planning notes and long bracket text get sung. Use asterisks for non-sung sound events, e.g. `*steel clash*`; Grenar says asterisks mean "this is not to be sung".
- Sources: [Jack Righteous](https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/optimize-suno-v6-custom-lyrics-prompt), [field guide](https://github.com/mttkllr/suno-field-guide). **Consensus.**

---

## 4. Metatags and switching delivery

### Section headers carry the delivery cue

- On v6, performance direction **inside the section header** is the recommended place: `[Verse 2 | hushed, close and dry, almost a whisper]`, `[Chorus: full voice]`, `[Verse 1 - measured eighth-note flow]`.
- Repeat the matching cue in Styles.
- **Keep cues to a few words.** Grenar sets a limit of 7 elements per pipe tag; more than 2–4 bracket tags in one section get ignored.
- Sources: [Roo](https://roo.beehiiv.com/p/how-to-prompt-suno-v6), [Replayed](https://replayedstudio.com/blog/why-suno-v6-sounds-different/), [MeriaApp](https://github.com/MeriaApp/suno-prompt-guide), [Undetectr hip-hop](https://undetectr.com/blog/suno-prompts-for-hip-hop). **Consensus.**
- **Compared with ours:** this matches what we do.

### v6 can ignore bare section labels

- One controlled Reddit test found v6 "often rolls straight through Verse / Pre-Chorus / Chorus / Bridge labels with little or no audible reset" ([Heho](https://heho.ai/blog/suno-v6-what-changed-for-lyrics)).
- Tags are also ignored when Styles describes **one flat energy level** ([Roo](https://roo.beehiiv.com/p/how-to-prompt-suno-v6)).
- **Fixes:**
  - Put an **arrangement change** in the header, e.g. `[Verse 2 | whispered, piano and pads only]` or `[Chorus | full band enters]`.
  - Add a `[Break]` or an instrumental bar before a delivery switch ([Undetectr](https://undetectr.com/blog/suno-v6-vocal-prompts)).
  - Make sure Styles describes dynamic contrast.
- **Compared with ours:** `CLAUDE.md` already says "let the arrangement follow it". Make the arrangement words explicit in each header.

### Verse and chorus delivered the same way

- Fill in a verse/chorus worksheet (pace, energy, holds, breath). Make **at least three rows differ**, or v6 delivers both sections the same way.
- Source: [Undetectr](https://undetectr.com/blog/suno-v6-vocal-prompts). One source.

### Whisper

The whisper is our weakest delivery and needs all of the following:

- a header tag (`[Whispered Verse]` or `[Verse 2 | whispered]`)
- short lines
- a sparse arrangement
- an "intimate" or "hushed" word in Styles

If Styles says only "powerful/anthemic", [Whisper] tends to be ignored. Don't write contradictions like "whispered belting"; describe the change over time instead ("starts whispered, builds to belt").

- Sources: [acetaggen](https://acetaggen.com/blog/adlibs-screams-stutters-directing-suno-vocal-performance), [hookgenius](https://hookgenius.app/learn/suno-vocal-effects/), [field guide](https://github.com/mttkllr/suno-field-guide). **Several** (mostly v4.5/v5).
- **Contradiction risk with ours:** our Styles say `soaring anthemic chorus`. Add the explicit section mapping from §2 so the whisper isn't overruled.

### Rap

- Suno defaults to melodic delivery. Push rap in Styles with "rap vocals", "rhythmic delivery", "aggressive rap", "tight to the beat", or "dry and forward", and in the header.
- **If a hook comes out sung when it should be rapped:** rewrite it as short rapped lines with pauses.
- A section tag alone (`[Rap]`) has no published v6 test.
- Sources: [Undetectr hip-hop](https://undetectr.com/blog/suno-prompts-for-hip-hop), [MeriaApp](https://github.com/MeriaApp/suno-prompt-guide). **Several.**

**Rap cadence by punctuation** (u/Grenar, medium reliability, v5):

- Hyphens tighten the flow; too many garble the words.
- Commas give micro-breaths.
- Periods give hard resets.

**Compared with ours:** consistent with our "hyphens push fast flow" note.

### Multiple characters with one voice

- **Map who leads each section**, including the final chorus.
- Don't change singer, tempo, genre and emotion all at once in one section.
- "Multiple characters in one song can still drift or merge despite careful instructions."
- Flagship v6 switches more consistently than v6-wild. Naming the voice in brackets made the lead clearer in one Reddit test.
- Sources: [Jack Righteous v6 drift](https://jackrighteous.com/en-us/blogs/guides-using-suno-ai-music-creation/suno-v6-voice-persona-drift-extend-bleeding-sections-fix), [mysoniq](https://www.mysoniq.com/blog/how-to-make-a-duet-in-suno), [Heho](https://heho.ai/blog/suno-v6-what-changed-for-lyrics). **Several.**

### Backing vocals and ad-libs

- **Parentheses** = backing vocals, at most 1–2 per line; they still work on v6. Dense lines at fast tempo collapse into unison.
- **Inline square-bracket ad-libs** such as `line [hey!] line`: 2–3 per verse, one word each ("Adlibs = punctuation, not sentences").
- **v6 no longer invents ad-libs or doubles** on its own, so write them in. Example Styles wording: "doubles her own voice in the final chorus".
- Sources: [field guide/Grenar](https://github.com/mttkllr/suno-field-guide), [Undetectr](https://undetectr.com/blog/suno-v6-vocal-prompts), u/ABucs260 via [Undetectr reactions](https://undetectr.com/blog/suno-v6-reactions), [Heho](https://heho.ai/blog/suno-v6-what-changed-for-lyrics). **Several.**
- **New to us:** the inline `[ad-lib]` form, and the fact that v6 needs ad-libs written out.

### Vocal effects

- **ALL CAPS** only on climax lines; "contrast is everything". Over-capitalizing kills the effect.
- **Stretching** a held word: `fa-a-a-ar`.
- **Stutter:** `w-w-w-wait` ("trap loves stuttering; folk doesn't").
- Source: Grenar via the [field guide](https://github.com/mttkllr/suno-field-guide). One creator, widely repeated.

### Intros and endings

- v6 often plays 30–60 seconds of music before the first word. Describe the intro: `[Intro | 4 bars, drums only]`.
- End with `[Final Chorus]` → `[Instrumental Outro]` → `[End]`. `[End]` is about 85–90% effective and fails when the last section runs long.
- Sources: [Heho](https://heho.ai/blog/suno-v6-what-changed-for-lyrics), [BILL JAKE](https://note.com/bill_jake/n/n364a35717cd9?hl=en), [field guide](https://github.com/mttkllr/suno-field-guide). **Several.**
- **New to us.**

### Myths and unreliable tags

- The "Super Suno Prompt" (a long instruction block in brackets) is obsolete and gets sung ([apipass](https://apipass.dev/blogs/does-super-suno-prompt-still-work)).
- Custom tags like `[2 Bar Rest]` are discarded.
- Mix tags (`[Mono]`, `[Wide Stereo]`) are only partly obeyed.
- "ethereal", "crescendo" and "realistic" are often ignored (u/Budget_Coach9124, 200+ tracks).
- Vocal-type tags in the lyrics box (e.g. "male vocal") are weaker than the Vocal Gender setting plus Styles.

---

## 5. Workflow

### How many takes

- **Proven creators** generate a lot: imoliver up to **100 versions**; Xania Monet "hits refresh a bunch".
- **Community norm:** 4–6 variations to choose a direction, then refine; about 50–100 credits per polished track (Blake Crosley). A Reddit roundup reports 8–10 takes, keep the best 2 ([aitooldiscovery](https://www.aitooldiscovery.com/guides/suno-ai-reddit)).
- **Judge both takes** of a pair before changing anything. **Consensus.**

### Draft cheaply

- Draft lyrics and structure on **v6-mini**. Finish on **v6** with Variety 0, changing one layer per generation.
- Sources: [Roo](https://roo.beehiiv.com/p/how-to-prompt-suno-v6), [Replayed](https://replayedstudio.com/blog/why-suno-v6-sounds-different/). **Several.**

### Fix sections instead of rerolling

- Pick the best take, then use **Replace Section** (Song Editor) on the weak parts. Budget 2–5 attempts per section.
- Choose a span that allows a musical handoff, not a single syllable, and target the **boundary** when a transition is rough.
- Before editing, write down what's wrong, what must stay, and what the replacement must do.
- In Studio, Replace keeps the original audio in take lanes.
- Download once, at the end: downloads are capped at 20/month on Pro, and the limits are retroactive.
- Sources: [Jack Righteous](https://jackrighteous.com/en-us/blogs/guides-using-suno-ai-music-creation/song-editor-in-suno-v5-workflow), [Blake Crosley](https://blakecrosley.com/guides/suno), [Replayed](https://replayedstudio.com/blog/why-suno-v6-sounds-different/). **Consensus.**
- **Replace settings people use (v5):** Weirdness 20–30, Style Influence 60–70, Audio Influence 70–80 ([field guide](https://github.com/mttkllr/suno-field-guide)).

### Plain-language line edits (new in v6)

- Suno added edits like "change 'love' to 'light'".
- **Mixed reports:** one creator got a different track three times when swapping a single phrase ([Undetectr reactions](https://undetectr.com/blog/suno-v6-reactions)). Treat it as unreliable.

### Extend

- Cut at a clean boundary (a fill or rest, not a held note), start the extension with a section tag, give the new section one job, and check its first words.
- Sources: [Jack Righteous drift](https://jackrighteous.com/en-us/blogs/guides-using-suno-ai-music-creation/suno-v6-voice-persona-drift-extend-bleeding-sections-fix), [Blake Crosley](https://blakecrosley.com/guides/suno).

### Persona or Voice for the series

These are options; our files don't cover them.

- Make one strong keeper take with a **clean, low-reverb, upfront vocal**, then save it as a Persona and reuse it for each song.
- A Persona captures the processed sound, not an identical singer. Don't build one from distorted vocals.
- Keep the vocal description text and sliders **identical** across songs.
- **Caveat for us:** guides suggest separate personas for rap and ballad characters. One Persona may resist switching between rap, whisper and belt. Test it before adopting.
- **Voices** (your own uploaded voice, 15 s–4 min) exist on paid plans.
- Sources: [Jack Righteous](https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/suno-personas-keep-the-same-voice-across-songs), [songsmith](https://songsmith.studio/blog/suno-album-cohesion-cheat-sheet), [Blake Crosley](https://blakecrosley.com/guides/suno). **Several.** Little of this is confirmed on v6.

### Cover

- Cover old v5.5 keepers in v6 rather than re-prompting them; the cover anchors melody and structure.
- For a bigger mix of an existing take, Cover with high Audio Influence and a sound-only prompt.
- Sources: [Replayed](https://replayedstudio.com/blog/why-suno-v6-sounds-different/), [Undetectr](https://undetectr.com/blog/suno-v6-mastering-prompts).

### Remaster

- Reviews are mixed. Undetectr suggests Variation: Subtle and Style: Clarity; other users heard it get worse.
- Sources: [Undetectr muffled](https://undetectr.com/blog/suno-v6-muffled-vocals), via search summary. **Compared with ours:** keep Remaster as a "try" option, not a fix.

### Stems and post-processing

- A master can't pull a buried vocal out of the mix; stems are the real fix.
- **Suno stem pricing:** Auto Split is 50 credits for up to 12 stems; Split from Mix is 10 per stem.
- Suno's stems are MP3-grade, cut off around 17 kHz. UVR5 is the free alternative people recommend.
- **EQ after export:**
  - cut the instrumental 2–3 dB at 250–350 Hz
  - add 1.5–3 dB of vocal presence at 2–5 kHz
  - don't master louder than about −14 LUFS
- v6 output is quieter and more dynamic than v5.5, so set loudness at mastering.
- Sources: [Undetectr muffled](https://undetectr.com/blog/suno-v6-muffled-vocals), [field guide](https://github.com/mttkllr/suno-field-guide), [Blake Crosley](https://blakecrosley.com/guides/suno). **Several.**

### Testing discipline

- Change one variable per generation, keep a log, and keep the better words rather than automatically the newer version.
- Expect about a week of generations before you can predict v6.
- Sources: Jack Righteous, Replayed, Blake Crosley. **Consensus.**

---

## 6. Common mistakes they warn about

**Prompt mistakes**

1. Leaving Variety above 0 and then wondering why the Styles weren't followed.
2. Reusing v4.5/v5 prompt libraries unchanged on v6.
3. Writing artist names, "no X" negatives, verdict words or numeric mix values in Styles.
4. Overstuffing Styles with story, lyrics and sound all at once.
5. Contradictions such as "intimate" next to "stadium-sized" (whisper vs. anthemic).
6. Long Exclude lists, which leak.

**Lyrics mistakes**

7. Dense lyrics with no delivery cues, which come out read rather than sung.
8. Filling the lyrics field to the maximum.
9. Every section unnumbered `[Verse]`, so all verses get the same melody.
10. Capitalizing everything.

**Workflow mistakes**

11. Regenerating the whole song for a one-section problem.
12. Changing several settings at once.
13. Expecting Max Mode or Remaster to fix a vocal that is buried from the first bar.

---

## 7. Proposed edits to our files (summary)

**`suno.md`**

- Variety: **Normal → 0**. Strong consensus, from Suno's own FAQ.
- Add the model choice: v6 for finals; v6-mini for drafts; v6-wild as the fallback for metal or flat takes.
- Max Mode: drop "2×" unless verified, and add "for late-song drift, not for muffled-from-bar-1".
- Weirdness: reconcile `suno.md` (40–50%) with `CLAUDE.md` (≤35%).
- Styles: allow sentence form, about 250–450 characters. Order: genre/BPM, then voice with a per-section delivery map, then instruments with jobs, then one production line ("lead vocal dry and upfront").
- Exclude: 3–5 nouns maximum.
- Lyrics:
  - Number verses.
  - Use an identical chorus.
  - Write `[Intro | length, instruments]`.
  - End with `[Final Chorus]` / `[Outro]` / `[End]`.
  - Inline `[ad-lib]` form, and v6 won't invent ad-libs.
  - Asterisks for non-sung sounds.
- Practical lyric length: about 1,800–2,200 characters, with the song under about 3:30. Otherwise plan an Extend.

**`CLAUDE.md` step 3**

- Per-character line targets: Peggy rap 10–12 even syllables; Sora whisper 2–6 words per line; Soulmayhem and chorus 6–8 syllables ending on open vowels.
- Put an **arrangement change in every delivery header**, and a `[Break]` before switches.
- Add "intimate/hushed" to the Styles sentence so the whisper isn't overruled by "anthemic".

**Workflow**

- Generate 4–6 takes, pick the best, fix with Replace Section (2–5 tries per section), and download once.
- Consider a Persona built from the best clean take of song 05 for series consistency, after testing that it can still switch deliveries.

**Worth one A/B test each:**

- "Broadway musical clarity" in Styles
- `[Silence]` at line ends for rushed verses
- v6-wild for the metalcore blend
