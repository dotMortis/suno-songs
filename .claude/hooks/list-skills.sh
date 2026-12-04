#!/usr/bin/env bash
# SessionStart: show the user which repo skills they can run.
dir="${CLAUDE_PROJECT_DIR:-.}/.claude/skills"
msg="🎵 Skills in this repo:"
for f in "$dir"/*/SKILL.md; do
  [ -f "$f" ] || continue
  name=$(sed -n 's/^name: *//p' "$f" | head -1)
  desc=$(sed -n 's/^description: *//p' "$f" | head -1 | sed 's/\. Use when.*//')
  msg+=$'\n'"  /$name: $desc"
done
jq -n --arg m "$msg" '{systemMessage: $m}'
