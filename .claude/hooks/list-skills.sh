#!/usr/bin/env bash
# SessionStart: show a short how-to for making a new song, step by step.
# systemMessage is what the user sees; additionalContext tells Claude the same.

read -r -d '' guide <<'EOF'

══════════════════════════════════════════════════════════════
   🎵  WoW Forever songs: how to make a new song
══════════════════════════════════════════════════════════════

  1️⃣  Plan the chapter        type  /story-point
      Claude asks what the party did (dungeon, levels, moments)
      and writes it into STORY.md. Lore research runs by itself.

  2️⃣  Write the song          type  /write-song
      You get lyrics + Styles + settings to paste into
      suno.com → Create → Custom. Generate, listen, then tell
      Claude what you liked or didn't. Repeat until it's good.

  3️⃣  Draw the cover          type  /cover-art
      Claude draws cover.png in songs/NN-name/.

  4️⃣  Upload the cover        (by hand on suno.com)
      Open the song → Edit → Change cover image → pick
      songs/NN-name/cover.png. Add the song to the
      WoW Forever playlist if it isn't there yet.

  💡 Not sure where the story is?  Ask: "where are we in the story?"
EOF

context="The user just opened this repo. They saw this how-to: ${guide}
If their first message is vague (hi, help, what now, what can I do), point them to the next step in this list based on STORY.md."

jq -n --arg m "$guide" --arg c "$context" \
  '{systemMessage: $m, hookSpecificOutput: {hookEventName: "SessionStart", additionalContext: $c}}'
