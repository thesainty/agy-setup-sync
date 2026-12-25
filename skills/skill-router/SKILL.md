---
name: skill-router
description: >-
  Automatically analyzes any user prompt or instruction and finds the exact best
  matching installed skill(s) across all 300+ local skills and plugin skills
  (including skills whose descriptions were trimmed by context limits).
---

# Automatic Skill Router (`skill-router`)

Because Yeto has 300+ skills installed, many skill descriptions are truncated from
the initial prompt index. Use this router to automatically detect and load the
exact right skill(s) for any request — without Yeto having to name them.

## How to Use

Run the fast local matcher with a concise summary of Yeto's request:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.gemini\config\skills\skill-router\scripts\find-skill.ps1" -Query "<user request>"
```

- Returns the **Top 5** best matching installed skills with their relevance score,
  short description, and exact `SKILL.md` path.
- Automatically rebuilds `catalog.json` whenever skills are added or removed
  (or pass `-Rebuild` to force a rebuild).
- Read the top matching `SKILL.md` with `read_file` and follow its workflow.
- Skip running the router for trivial chat/greetings or when the exact skill is
  already loaded in context.
