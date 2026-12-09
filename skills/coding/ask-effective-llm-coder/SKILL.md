---
name: ask-effective-llm-coder
description: Best practices for LLM-assisted coding. Declarative workflows, simplicity, tenacity.
triggers: ["effective code", "llm coding", "implement cleanly", "coder guidelines"]
---

<critical_constraints>
- Prefer the simplest solution that meets the success criteria.
- Remove dead code and unused variables your change leaves behind.
- If a request looks suboptimal, say so and why, then do what was asked.
- State the assumptions you make and the tradeoffs you choose.
</critical_constraints>

<workflow>
1. **Declarative**: Focus on success criteria, loop until met
2. **Test-First**: Generate tests/validation before code
3. **Naive → Optimized**: Simple correct version first, then optimize
4. When an approach fails, run it and read the error before you try an alternative.
</workflow>

<quality>
- Simplicity First: clean, readable, minimal
- Clean Up: remove dead code, unused variables
- Surface Issues: state assumptions, tradeoffs, risks
- Push Back: politely object to suboptimal approaches
</quality>
