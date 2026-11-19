# Skills

A skill is a folder with a `SKILL.md`: instructions the agent loads only when it needs them, instead of carrying them in the system prompt on every question.
Every skill folder you put here, the agent gets. There are none yet.

```
skills/
└── opening-hours/
    ├── SKILL.md         # required
    ├── references/      # optional: documents the skill can load
    └── scripts/         # optional: scripts the skill can read or run
```

`SKILL.md` starts with a name and a description. The name has to match the folder name.
The model sees the name and the description of every skill, and loads the rest only when it decides it needs it:

```markdown
---
name: opening-hours
description: How to answer questions about when the frituur is open.
---
Read opening_hours.md before you answer. ...
```

The format is the open Agent Skills format: https://agentskills.io
