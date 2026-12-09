---
name: ask-adr-logger
description: Record Architectural Decision Records for significant technical decisions.
triggers: ["log adr", "record decision", "create decision record", "choosing technology"]
---

<critical_constraints>
- If the project already keeps decisions elsewhere (a wiki or a decisions file its AGENTS.md or CLAUDE.md names), record the decision there in its existing format instead of creating `docs/ADR/`.
- Otherwise use the standard ADR format with Title, Context, Decision and Consequences.
- Number ADR files in sequence (001, 002, ...).
</critical_constraints>

<when_to_use>
- Tech stack change (e.g., "Switch to Tailwind")
- Design pattern adoption
- Major dependency added/removed
- Structural codebase change
</when_to_use>

<usage>
```bash
python scripts/create_adr.py --title "Use Tailwind CSS"
```
Creates: `docs/ADR/001-use-tailwind-css.md`
</usage>

<template>
**Title**: The decision name
**Context**: Problem and options considered
**Decision**: What was chosen and why
**Consequences**: Trade-offs (good and bad)
</template>
