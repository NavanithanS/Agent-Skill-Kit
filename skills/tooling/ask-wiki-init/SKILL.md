---
name: ask-wiki-init
description: Scaffolds the LLM Wiki pattern into any project — a persistent, compounding knowledge base maintained by AI agents.
triggers: ["init wiki", "setup wiki", "create wiki", "install llm wiki", "setup knowledge base", "bootstrap wiki", "add wiki to project"]
version: 1.0.0
inputs: {}
permissions:
  - filesystem:write
---

<critical_constraints>
1. **Idempotent**: If `wiki/` exists, stop and tell the user; never overwrite it.
2. **Smart inject**: Wrap injected rules in `<!-- ASK:wiki-rules:start -->` / `<!-- ASK:wiki-rules:end -->`; replace the block if present, append if not.
3. **Domain-aware**: Fit the SCHEMA.md entity types to the project type.
4. **Read the pattern**: Read `references/llm-wiki.md` before scaffolding (layers: sources, wiki, schema; ops: ingest, query, lint).
</critical_constraints>

<process>
### 1. Pre-Flight
- Load `config/identity.json` and assume the Persona.
- Load `config/settings.yaml`.
- `wiki/` exists? → STOP.
- `.docs/decisions.md` exists? → Note overlap with `ask-project-memory`.

### 2. Detect Project
Scan manifests: `package.json`, `composer.json`, `pyproject.toml`, `pubspec.yaml`, `Cargo.toml`, `go.mod`, `Gemfile`.
Extract: project name, language, framework. No manifest? → Ask user or use generic template.

### 3. Scaffold Base
Create from `resources/schema-template.md`:

```
wiki/
├── SCHEMA.md     # Replace {{PROJECT_NAME}}, adapt structure to project domain, AND generate a custom "Source of truth" table mapping 5-10 facts to specific codebase files.
├── index.md      # Section headers based on domain
├── log.md        # First entry: "[YYYY-MM-DD] ingest | Wiki initialized"
├── overview.md   # Will be populated in next step
```

### 4. Deep Auto-Ingestion
Read `resources/auto-ingestion.md` and follow it: plan 7-15 pages in `wiki/INGESTION_PLAN.md`, write them one at a time, write `overview.md`, link the wiki from `README.md` and `AGENTS.md`, fill `index.md`, then delete the plan file.

### 5. Inject Rules
Read `resources/wiki-rules.md`. For each existing config from `config/settings.yaml` (`target_configs`):
- Delimiters present → replace block.
- No delimiters → append block.
- File missing → skip.

### 6. Gitignore
Append `wiki/.obsidian/` to `.gitignore` if not present.

### 7. Report
List all scaffolded files, generated content pages, and updated configs.
</process>

<heuristics>
- **No README**: Use directory name as project name.
- **Monorepo**: Ask user which package the wiki covers.
- **Existing `wiki/` with a different structure**: leave it unchanged and tell the user.
</heuristics>
