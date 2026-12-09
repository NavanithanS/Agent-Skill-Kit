---
name: ask-project-memory
description: Maintain project brain with architectural decisions in memory file.
triggers: ["record decision", "we decided to", "update project memory", "check past decisions"]
---

<critical_constraints>
- If the project already keeps decisions somewhere (an ADR folder, a wiki, or a decisions file its AGENTS.md or CLAUDE.md names), use that log instead of `.docs/decisions.md`.
- Read the decision log before you record or rely on a decision.
- If a request conflicts with a recorded decision, say which decision and ask before you go against it.
- Append new decisions in the format below.
</critical_constraints>

<workflow>
1. **Read**: Check if `.docs/decisions.md` exists
2. **Update**: Append new decision in structured format
</workflow>

<format>
```markdown
## [Date] Decision: Use UUIDs
* **Context:** Needed for security/scaling.
* **Decision:** All new migrations must use `$table->uuid('id')`.
* **Status:** Accepted.
```
</format>
