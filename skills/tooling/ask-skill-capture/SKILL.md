---
name: ask-skill-capture
description: Capture conversation lessons as permanent reusable skill files.
triggers: ["capture as skill", "save this workflow", "create skill from this", "remember how we did this"]
---

<critical_constraints>
- Show the user the draft, and save it only after they approve it.
- Draw the lessons from the recent conversation (roughly the last 10-20 turns).
- Use the standard SKILL.md format with frontmatter (template below).
</critical_constraints>

<workflow>
1. **Extract**: Review recent conversation for:
   - Constraints: "Don't do X", "Always do Y"
   - Patterns: file structures, naming conventions
   - Tools: specific libraries used
2. **Draft**: Generate SKILL.md with constraints/workflow
3. **Verify**: Ask user to confirm versions/commands
4. **Save**: Write to `~/.agents/skills/<name>/SKILL.md` and link it from `~/.claude/skills/<name>/SKILL.md`, as the other skills are; for a project-only skill, use the project's `.agents/skills/` and `.claude/skills/` instead.
</workflow>

<template>
```markdown
---
name: <skill-name>
description: "<What it does, in one sentence>. Use for: <phrase1>, <phrase2>."
---

<critical_constraints>
- [Rule that must not bend], because [reason from this session].
- [Required action], because [reason].
</critical_constraints>

<workflow>
1. Step one
2. Step two
</workflow>
```
</template>

<example>
User: "Capture this as deploy-protocol"
Agent extracts: use force:true, check dist/ folder
Creates: deploy-protocol skill with those as rules
</example>
