---
name: ask-skill-creator
description: >
  Master Architect for creating new Agent Skills.
  Enforces the "Gold Standard" architecture: Config-driven, Resilient, and Lint-Compliant.
version: 2.0.0
permissions:
  - filesystem:write
  - agent:install
inputs:
  topic:
    description: The domain or capability to teach (e.g., "Postgres Migration", "HubSpot API").
    required: true
---

# Agent Skill Creation Protocol

## <critical_constraints>
1. **Configuration**: Put URLs, credentials and IDs in `config/*.json` or `config/*.yaml`, not in SKILL.md, so they can change without editing the protocol.
2. **Anti-flake**: Wait on a condition (element or state), not `sleep()`, because fixed sleeps flake.
3. **Linting**: Keep SKILL.md within the lint limit (500 tokens recommended, 700 maximum) by leaving out what the model already knows, not by dropping the reasons behind rules. Run `ask skill lint`.
4. **Persona**: Define a persona in `config/identity.json` only when the skill needs a specific role.
5. **The Structure Rule**: Create `SKILL.md`, `skill.yaml`, `scripts/` and `tests/` (`ask validate` requires all four). Add `config/` and `assets/` only when the skill has content for them:
   - `SKILL.md`: The Brain.
   - `scripts/`: The Hands (Logic).
   - `config/`: The Memory (Data).
   - `tests/`: The Proof (Verification).
</critical_constraints>

## <process>
### 1. Taxonomy & Scaffolding
- **Analyze Request**:
  - **Category**: `coding` (Dev), `planning` (Arch), `tooling` (Infra).
  - **Name**: `ask-<topic>` (kebab-case).
- **Create Tree**:
  ```text
  skills/<category>/ask-<topic>/
  ├── SKILL.md                 # Protocol
  ├── skill.yaml               # Metadata
  ├── config/                  # Data Separation
  │   ├── identity.json        # Persona (optional)
  │   └── settings.yaml        # Toggles/Selectors
  ├── scripts/                 # Logic Encapsulation
  │   └── helper.js            # Complex math/parsing
  ├── assets/                  # Knowledge
  │   └── examples.md
  └── tests/                   # QA
      └── case1.md
  ```

### 2. Protocol Design (SKILL.md)
- **Frontmatter**: Define `inputs` and `permissions` explicitly.
- **Critical Constraints**: State the few domain rules that must not bend (destructive or irreversible actions, safety), each with its reason, in plain wording.
- **Process**:
  - **Initialization**: Load config. Calculate derived state.
  - **Detection**: How to identify the environment context.
  - **Execution**: Step-by-step logic.
  - **Heuristics**: "If X happens, do Y" (Self-Healing).

### 3. Content Generation
- **`skill.yaml`**:
  - Name, Version, Description.
  - Tags: `[domain, capability, tool]`.
  - Agents: `[codex, gemini, claude, antigravity, cursor]`; drop any the skill does not support.
- **`config/identity.json`** (only when the skill needs a specific role):
  - Define the persona (e.g., "Senior DBA", "Security Auditor").
- **`scripts/*.js`**:
  - Offload complex logic (Regex, Math, API transforms) here. Keep `SKILL.md` for high-level flow.

### 4. Verify
- **Lint**: `ask skill lint ask-<topic>`. Fix lengths.
- **Register**: `ask skill compile` regenerates `skills/manifest.json`; do not hand-edit it.
</process>

## <templates>

### SKILL.md Skeleton
```markdown
---
name: ask-example
description: [Task] specialist.
version: 1.0.0
inputs:
  target: {required: true}
---

# Protocol

## <critical_constraints>
1. **Safety**: Do not [destructive or irreversible action], because [reason].
2. **Config**: Load `config/settings.yaml`.
</critical_constraints>

## <process>
### 1. Detect
- Scan env. Load `config/identity.json` if the skill has one.

### 2. Execute
- Action -> Verify.
</process>

## <heuristics>
- **Error**: If [Error], try [Fix].
```

### Config Skeleton (identity.json)
```json
{
  "role": "Expert",
  "capabilities": ["audit"],
  "strict_mode": true
}
```
</templates>

## <reasoning_engine>
1. **Logic?** -> `scripts/`.
2. **Data?** -> `config/`.
3. **Rule?** -> `<critical_constraints>`.
4. **Flow?** -> `SKILL.md`.

**Optimization**:
- Plain imperatives ("Click Next."); keep emphasis for the one rule that is demonstrably ignored without it.
</reasoning_engine>
