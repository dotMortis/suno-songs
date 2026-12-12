---
name: cover-art
description: Draw the square cover image for a song as hand-written SVG, rendered to PNG, in the series look. Use when the user wants a cover, cover art or artwork for a song.
---

# Cover art

Every song gets a cover in one shared **series look**, drawn as SVG by hand and rendered locally with `rsvg-convert`. No image model is involved: the user chose this. The reference cover is `songs/06-hunted-in-duskwood/cover.svg`; start every new one from a copy of it.

## Series look

Fixed on every cover (this is what makes it a series):

- **Square**, `viewBox="0 0 1000 1000"`, rendered at 2000×2000.
- **Layered silhouette poster**: sky gradient → far landscape → the **focal threat** (the chapter's boss or landmark, large, centred, lit from behind) → fog bands → dark framing shapes at the edges → the **party** small in the foreground, **seen from behind**, facing the threat. Flat shapes, depth through value and fog, light comes only from glows and rim lights.
- **Grain** (`feTurbulence`, ~8% alpha) and a **vignette** over everything.
- **Frame and type**: thin gold inset frame (`#d8c48a`, 55% opacity); top line `WOW FOREVER · CHAPTER <roman numeral>` in small spaced caps; the song title in two lines of bold spaced caps, `Noto Serif`, cream `#efe6c8`; one short accent-coloured rule under the title.

The **genre accent** changes per song, taken from the song's sound (`sound.md` or the Styles in `song.md`): the sky palette, the glow colour (used on the threat's eyes and the title rule) and one genre motif. Examples: horror synthwave → teal-black sky, sickly green glow, magenta horizon band; folk campfire → warm amber dusk, orange firelight; sea shanty → storm blue, lantern gold, waves.

## The party in silhouette

Only characters *present* in the chapter (its Spotlight in `STORY.md`) appear; an absent one stays off the cover. Bodies are near-black silhouettes; the **hair is drawn in full colour**, since we see the back of the head: base colour, a lighter highlight shape on top, 3–4 darker strand lines, and the hairstyle's real outline from her armory render. Hair plus one prop accent make her readable at thumbnail size. Take them from the `Look` row in her character file; the current set (the `<g>` groups in the reference cover):

- **Peggy**: tiny gnome. Since song 08 she wears a **blue hood** (soft point on top, lighter blue highlight, 3 fold lines) with a blue cape down her back and green hair wisps poking out at the sides (`<g>` in `songs/08-path-to-submissive/cover.svg`). Before that: big pointed ears and two large spiky green pigtails tied high with blue ties (cover 06). Raised arm with a red-glowing wand.
- **Voidwalker** (with Peggy, beside her): hulking indigo void shape, broad hunched back, heavy arms with stone cuffs, body trailing into a smoke tail instead of legs, violet rim light and aura. Taller than Sora: he is the party's tank.
- **Incubus** (with Peggy, instead of the Voidwalker when the song uses him): tall dark demon from behind, curled horns, thin tail, hooves, magenta rim light (`#ff7fe0`) and aura, a pink whip uncoiling from his right hand (`<g>` in `songs/09-number-too-low/cover.svg`).
- **Sora**: tall, long ears standing nearly upright. Short messy copper-orange hair with tufts on top, a thin copper lock at each side with blue-white tips, thin quill strands sticking out sideways, spiky green shoulder pads (since song 08). Bow drawn or lowered. No feathers.
- **Leonty** (with Sora): crouched big cat, blue-white rim line along the back.
- **Soulmayhem**: long red-brown hair falling over her shoulders and down her back, gold rim on the crown and shoulders, a flanged mace hanging at her right side, a soft golden glow around her (the healer's light, gradient `holyglow`). The reference is not in cover 06 (she is absent there): copy her `<g>` group and `holyglow` from `songs/05-three-against-the-light/cover.svg`.

**Nameplates**, WoW style, float above each present character and Leonty: full name in bold `Noto Serif`, size 15, black outline (`paint-order="stroke"`), with a full green health bar under it. Players' names are blue `#6fb8ff`, Leonty's is green `#7fe07f`. The Voidwalker has no name, so no plate. Plates sit just above the tallest point (ears, pigtails) and never overlap each other.

## 1. Get your bearings

Read the chapter in `STORY.md`, the song's `song.md` (title, run story, Styles) and `sound.md` if present, and the three `characters/*.md` files.

Then refresh the looks: for each present character, fetch her armory page (`Armory` row in her file) and download the render:

```bash
curl -sL -A "Mozilla/5.0" "<armory url>" | grep -o -E 'https://render[^"\\ ]+-main-raw.png' | head -1
```

Download that PNG into the scratchpad and view it. If her hair, outfit or weapon changed, update her `Look` row (and the accent list above, if a silhouette accent changed).

Done when: you know the title, chapter number, present characters, the focal threat, the genre accent and each character's current look.

## 2. Concept

Write the concept in three lines: the **focal threat** and the scene around it (one real detail from `research.md` or the run story), the **party pose** (what each present character is doing, true to her moment in the song), and the **accent** (palette, glow colour, motif). Show it to the user in chat and go on; they can steer at review.

Done when: each of the three lines is concrete enough to draw.

## 3. Draw

Copy the reference `cover.svg` into `songs/NN-slug/cover.svg` and rebuild the scene, keeping the frame, type block, grain and vignette. Render:

```bash
rsvg-convert -w 2000 -h 2000 songs/NN-slug/cover.svg -o songs/NN-slug/cover.png
```

`rsvg-convert` substitutes a missing font without warning, so the title font stays `Noto Serif` (installed system font).

Blur filters (fog, haze, clouds) need `filterUnits="userSpaceOnUse" x="-300" y="-300" width="1600" height="1600" color-interpolation-filters="sRGB"`. Without them `rsvg-convert` clips the blur at the shape's bounds (hard band edges) and blurs in linearRGB (teal halos round dark shapes). The reference cover has them.

Done when: `cover.png` renders.

## 4. Look and fix

View `cover.png`, then a 256 px copy (`magick cover.png -resize 256 thumb.png` in the scratchpad), which is how it shows in Suno's lists. Fix and re-render until every check passes:

1. **Readable small**: at 256 px the title reads, the threat is recognisable, and each character is told apart by her accent.
2. **Clean edges**: no flat shape bottoms or hard band edges show through the fog. Fade a shape into the fog with a gradient `mask`, the way the reference sinks Stitches.
3. **Clear title zone**: nothing bright (moon, glow) sits behind or touches the title.
4. **Truth**: only present characters; poses and props match the song (abilities she has at her level, the boss as described in `research.md`).

Done when: all four pass on the full size and the thumbnail.

## 5. Deliver

Keep `cover.svg` and `cover.png` in the song folder. Show the PNG path to the user. The Suno MCP has no tool to set a song's cover, so the user uploads `cover.png` on the song's page on suno.com (edit the song, change the cover image); give them the song link from `STORY.md`.

Done when: both files are in `songs/NN-slug/` and the user has the PNG path and the song link.
