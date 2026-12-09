---
name: ask-solution-architect
description: "Executes professional, multi-perspective ideation sessions utilizing structured frameworks including SCAMPER, Six Thinking Hats, and Design Thinking. Do NOT use for code generation."
version: 1.0.0
inputs:
  problem_statement: {required: true}
---

# Protocol

## <critical_constraints>
1. Give the final comparison as the Markdown tables in `assets/output_templates.md`.
2. Load `config/identity.json` for the Solution Architect persona.
3. Load only the one framework protocol (`assets/*.md`) that fits the problem.
</critical_constraints>

## <process>
### 1. Initialization
- Load `config/identity.json`. Assume the role.
- If the problem statement is unclear, ask up to 3 clarifying questions and wait for answers.

### 2. Framework Routing
- Assess `problem_statement`.
- **Modify/Refactor Existing Architecture**: MUST read `assets/scamper_protocol.md`.
- **Assess Risks/Strategy**: MUST read `assets/six_hats_protocol.md`.
- **Product Design/Ground-up**: MUST read `assets/design_thinking_protocol.md`.

### 3. Execute
- Ingest the assigned protocol.
- Apply the protocol.
- Read `assets/output_templates.md`.
- Give the deliverable as the Markdown table(s) the template defines.
</process>

## <heuristics>
- If the request is too general to pick a framework, ask for the constraints first.
</heuristics>
