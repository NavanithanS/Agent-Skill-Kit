---
name: ask-brainstorm
description: Explores intent, requirements and design before implementation, when the user asks to brainstorm or the requirements are unclear.
triggers: ["brainstorm this", "have an idea", "figure out requirements", "explore options"]
---

<critical_constraints>
- Don't write implementation code until the user approves a direction.
- Find out what the user is trying to achieve and how they'll judge success.
- When more than one approach is viable, compare them with pros and cons.
- Summarize the direction and get explicit approval before implementing.
</critical_constraints>

<process>
1. **Understand Intent**: What are they trying to achieve? Why now? What's success?
2. **Gather Requirements**: Functional (what it does) + Non-functional (performance, constraints)
3. **Explore Options**: Multiple approaches, pros/cons, edge cases
4. **Confirm Alignment**: Summarize direction, get explicit approval
</process>

<output>
Clear, agreed-upon plan or design decisions that guide implementation.
</output>

<when_to_use>
- Before new feature or component
- Before significant behavior modification
- When requirements are vague
- When multiple valid approaches exist
</when_to_use>
