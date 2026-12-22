# 🚀 Agent Skill Kit Releases

## v0.10.2
**Date**: December 21, 2026
**Theme**: Skills That Reach the Agent Intact

Two prompt audits against current Claude models found skill text written for
older ones, and an install bug that kept Claude Code from seeing trigger
phrases at all. This release fixes both. No commands, flags or skill formats
changed.

### 🧩 Installed Skills Now Read Correctly
- **One frontmatter block per skill.** The universal adapter put its own block above the skill's block, and Claude Code reads only the first one. Installed skills now carry one block with `name`, `description` and `version`.
- **Triggers reach Claude Code.** Claude Code picks a skill by its `description` and ignores `triggers:`. The trigger phrases are now added to the description as "Use for: …".

### ✂️ Plain Rules Instead of Pressure Wording
- `❌ NO / ✅ MUST` lists, "MUST IMMEDIATELY" and similar boosters are now plain rules with their reasons, across more than a dozen skills.
- No reasoning tags in visible output (`ask-code-reviewer`, `ask-solution-architect`), no standing "must delegate" rule (`ask-parallel-auditor`), no fixed output caps.
- `ask skill lint` now suggests "state the rule plainly, with its reason" instead of pushing you back to ✅ MUST.

### 🎯 Skills That Fit Your Project
- Decision-log skills (`ask-project-memory`, `ask-adr-logger`, `ask-buildmaster`) use your existing decision log, ADR folder or wiki first.
- `ask-laravel-architect`, `ask-shadcn-architect` and `ask-shadcn-mechanic` follow your project's own instructions and design system over their defaults.
- `ask-commit-assistance` and `ask-python-refactor` commit only when you ask. `ask-brainstorm` runs when you ask for it or the requirements are unclear.
- Repo audits route to skills that exist. Three audit skills pointed general audits to an `improve` skill that was never in the library.
- Clearer descriptions for `ask-bug-finder`, `ask-python-refactor`, `ask-pdf-processing` and five more.

### 🗑️ Removed
- `ask-ast-mapper` and `ask-context-janitor` left the library (41 skills, was 43). Installed copies stay until you delete their folders.

### ⬆️ Upgrading
Every changed skill has a new patch version, so `ask update` picks them up.

```bash
pip install --upgrade agent-skill-kit
ask update
```

## v0.10.1
**Date**: October 4, 2026
**Theme**: Output You Can Read

Agents now do more of the work, so more of our time goes into reading what they
produced. This release adds two tools for that, based on
[Andrej Karpathy's post](https://x.com/karpathy/status/2105819303471976479) on
understanding LLM output. It also fixes the docs site and the Homebrew release
path after v0.10.0.

### ✍️ New Skill: `ask-ste-writing`
- Applies about 80% of **ASD-STE100 Simplified Technical English**, the controlled language of aircraft maintenance manuals.
- Hard limits: 20 words per instruction, 25 per description, 6 sentences per paragraph, noun clusters of 3 words or fewer.
- No progressive or perfect tenses, and no passive voice in procedures. Plain words: *use*, not *utilize*; *before*, not *prior to*.
- Ships `scripts/check_ste.py`, a standard-library checker you can pipe any draft into.

### 🗺️ `ask-explaining-code` 1.1.0: Pick the Format
- Replaces "always draw an ASCII diagram" with a format ladder: prose → ASCII/Mermaid diagram → a self-contained HTML explainer. Video is offered only on request.
- HTML explainers are disposable files written to the temp directory, laid out as a reference sheet with labelled panels and annotated real code.
- Now explains diffs, PRs and the agent's own changes, not only existing code.
- Depends on `ask-ste-writing`. `ask copy` installs both; this is the library's first `depends_on`.

### 🐛 Fixes Worth Knowing
- **Skill pages 404'd after v0.10.0.** A `_config.yml` plugin list removed `jekyll-readme-index`, and that plugin also skipped READMEs with front matter. `/skills/<category>/<name>/` URLs work again.
- **Page titles said "Agent Skill Kit" twice.** Fixed.
- **Homebrew could pin a checksum that never matches.** The formula checksum now comes from the file PyPI actually serves, and a re-run on an up-to-date tap no longer fails.
- **Homebrew install docs** now cover the `brew trust` step that current Homebrew needs for third-party taps.

### ⬆️ Upgrading
No commands, flags, or skill formats changed.

```bash
pip install --upgrade agent-skill-kit
ask update
```

`ask update` does not install new dependencies. If you already use
`ask-explaining-code`, add the new skill once:

```bash
ask copy claude --skill ask-ste-writing   # use your agent name
```

## v0.10.0
**Date**: September 5, 2026
**Theme**: Making the Library Findable

This release contains no CLI changes. It fixes something quieter and more
damaging: the project was **invisible to search engines**. A live audit found
zero pages indexed by Google for either the repository or the documentation
site — so nobody could find ASK unless they already knew its name.

### 🔍 The Site Is Now Crawlable
- **`sitemap.xml` exists.** There was no `_config.yml` at all, so GitHub Pages published every markdown file in the repo with no sitemap and no site metadata. Adding one enables `jekyll-sitemap` and excludes the ~275 pages that should never have been public — agent instruction files, test fixtures, and internal notes.
- **Every skill page is now distinct.** All ~400 published pages previously shared a single meta description. `scripts/add_skill_frontmatter.py` gives each skill a unique title and description from its `skill.yaml`, and CI now fails if a new skill ships without them.
- **The docs page went from 162 to ~880 crawlable words**, with canonical/Open Graph/Twitter tags and 42 real internal links. Its skill list was previously built entirely in JavaScript, so crawlers saw almost nothing.
- **New skill library hub** at `/skills/`, generated from the manifest, linking every skill page.

### 📦 Packaging & Provenance
- **`LICENSE` added.** MIT was declared in `pyproject.toml` but the file was missing, so GitHub reported the project as unlicensed — which quietly blocks adoption and directory listings.
- **PyPI now links home.** `[project.urls]` adds Homepage, Documentation, Repository, Changelog and Issues. The PyPI page previously linked nowhere at all.
- **`CITATION.cff`** for machine-readable authorship.

### 🐛 Fixes Worth Knowing
- **`ask --version` could silently drift.** `ask/__init__.py` hardcoded the version inside a `try`/`except` that could never trigger, leaving the real metadata lookup unused. It now reports the installed version.
- **Documented `ask copy` examples were wrong** — they used a `--agent` flag that does not exist. The correct form is `ask copy claude --skill <name>`.
- **Removed `skills/workflows/skill-creator/`** — unregistered, in a category the validator rejects, and superseded by `tooling/ask-skill-creator`.

### ⬆️ Upgrading
Nothing to migrate. No commands, flags, or skill formats changed.

```bash
pip install --upgrade agent-skill-kit
```

## v0.9.1
**Date**: August 2, 2026
**Theme**: Knowledge Bases & Safe Copy

> **Corrected:** this entry previously carried v0.9.0's content and date
> (May 24, 2026 — Remote Registries & Diff Viewer). See v0.9.0 below.

### 🧠 Two New Meta-Skills
- **`ask-wiki-init`**: Scaffolds a persistent, LLM-maintained knowledge base (`wiki/`) into any project.
- **`ask-hold-code`**: Enforces a planning-mode lock that prevents an agent from writing code until you approve the design.

### 🗄️ Database Indexing Review
- **`ask-impact-sentinel`** gained a mandatory indexing protocol: when it reviews code touching a database, it audits query paths and generates missing index migrations.

### 🛡️ Safe Copy Protocol Enforced
- Fixed a silent overwrite in `ask copy` where sidecar files (scripts, configs) were force-copied even when you chose to skip or rename on conflict.
- **`AntigravityAdapter`**: automatic legacy path migration (`.agent` → `.agents`, `~/.gemini/antigravity` → `~/.gemini/config`) to prevent data loss on older installs.

## v0.9.0
**Date**: May 24, 2026
**Theme**: Remote Registries & Diff Viewer

### 🌐 Remote Skill Registries
- **`ask install <url>`**: You can now directly install skills from any remote Git repository! The system will clone, parse, and safely integrate third-party skills into your Universal Source of Truth.

### 🔍 Interactive Conflict Diffing
- Ever wondered what changed before overwriting a skill? When conflicts occur during `ask copy`, `ask update`, or `ask install`, you can now select `[v]iew diff` to see a rich inline diff of the changes before deciding to overwrite or skip.

### 🛠️ Infrastructure Hardening
- **Smart Skill Parsing**: The skill registry now effortlessly handles 1-level deep flat skill directories alongside standard 2-level category directories.
- **Strict Token Linting**: Core skills (`ask-commit-assistance`, `ask-impact-sentinel`, `ask-shadcn-mechanic`) have been rigorously refactored to consume a smaller context footprint.

## v0.8.1
**Date**: April 11, 2026
**Theme**: Repository Strategy & Branch Safety

### 📖 Core Documentation & Guidelines
- Added **`AGENTS.md`**: Defines project structure, coding style, agent conventions, and PR guidelines.
- Added **`GEMINI.md`**: Explains the "Define Once, Deploy Anywhere" philosophy, adapter layer details, and the safe copy protocol.

### 🛡️ Safety Enhancements
- **`ask-commit-assistance` (v1.2.0)**: Agents now enforce a strict branch check that halts pre-commit processing if your current branch contains 'release'.

### 🧠 LLM-Maintained Wiki
- **Internal Knowledge Compounding**: Formalized the `wiki/` structure. New agents now inherit the project's cumulative history, architectural decisions, and release protocols directly from the repository, ensuring consistency across sessions.
- **`release-protocol.md`**: New wiki-mapped concept that ensures version synchronization across all endpoints (Homebrew, PyPI, CLI) is never missed.

## v0.8.0
**Date**: March 24, 2026
**Theme**: The Ideation & UI Mechanic Update

### 🛠️ New Skills
- **`ask-shadcn-mechanic`**: An expert maintenance skill for shadcn/ui. Built to strictly enforce layout components out-of-the-box, handle component customizations safely with CVA, resolve Tailwind CSS styling conflicts, and debug complex Dark Mode/Form validation issues smoothly without breaking UI/UX design integrity.

### 📐 Skill Standardizations
- **`ask-solution-architect`**: Fully revamped to match the robust "Gold Standard" architecture required by `ask-skill-creator`. Added configuration files for multi-framework ideations (SCAMPER, Six Hats, Design Thinking), scripts for intent parsing, and verified QA test scenarios.

---
## v0.7.0
**Date**: March 17, 2026
**Theme**: Smarter `ask copy` + Terminal UI Polish

### 🔍 Fuzzy Skill Name Matching

No more copy-pasting exact skill names. `--skill` now accepts partial names:

```bash
ask copy claude --skill fastapi-arch     # → ask-fastapi-architect (auto-resolved)
ask copy claude --skill laravel          # → shows 4 matches to pick from
```

Single matches resolve automatically with a hint. Multiple matches show a numbered list.

---

### 🧠 Project Stack Detection

Run `ask copy` in your project directory — ASK reads your dependency files and suggests skills before you even see the full list:

```
Detected: laravel, vue
Suggested: ask-laravel-architect, ask-laravel-mechanic, ask-vue-architect
```

Detects: **Laravel**, **Vue**, **Next.js**, **React**, **Flutter**, **FastAPI** from `composer.json`, `package.json`, `pubspec.yaml`, `requirements.txt`, and `pyproject.toml`.

---

### ⚡ Upfront Conflict Scan

Previously, conflicts surfaced one-by-one mid-copy. Now, all skills are pre-checked before anything is written. If conflicts exist, you choose a strategy once:

```
Warning: 2 skill(s) already installed: ask-laravel-architect, ask-vue-architect
1 skip all  2 overwrite all  3 ask per skill
Strategy [1/2/3] (1):
```

No more unexpected interruptions halfway through a bulk install.

---

### 🔎 Search/Filter in Interactive Skill List

The interactive skill picker now starts with a search prompt:

```
Search (Enter to list all): docker
1 match(es)
```

Type anything to filter by name or description. Press Enter to list all 38 skills.

---

### 🎨 Terminal UI Polish

All 12 command outputs have been refreshed with a consistent, minimal aesthetic inspired by pnpm/yarn:

- Emoji removed throughout
- `  ✓ skill-name → agent` for success
- `  ✗ skill-name reason` for failure
- `  – skill-name skipped` for skips
- `N copied · N skipped · N failed` dim summary lines
- No panel borders or heavy box styles
- `[bold]Header[/bold]  [dim]subtitle[/dim]` header pattern

---

## v0.6.0
**Date**: March 14, 2026
**Theme**: Interactive Wizard & GitHub Pages Docs Site

### 🧙 ask wizard — Guided CLI Workflow

A new top-level command that walks you through copy, purge, sync, or update in a friendly numbered-step UI:

```bash
ask wizard
```

You'll be guided through:
1. **Action** — copy, purge, sync, or update
2. **Skill selection** — multi-select with numbers or `all`
3. **Agent selection** — multi-select with compatibility hints
4. **Scope** — global or local

No more memorizing flags for common workflows.

---

### 🌐 GitHub Pages Docs Site

Agent Skill Kit now has a live docs site at **https://navanithans.github.io/Agent-Skill-Kit/docs/**

**Command Builder** — point-and-click command generation:
- Select one or more skills (with search + category filter)
- Pick an action: **copy** or **purge**
- Choose your agent (compatibility-filtered for copy; all agents + `all` for purge)
- Set scope (global / local)
- Get a ready-to-paste command — with a one-click copy button

**Skill Browser** — explore all 38 skills:
- Search by name, description, or trigger phrase
- Filter by category
- See agent compatibility badges per skill
- Click `+ Select` to instantly load a skill into the Command Builder

**Dark mode** — full shadcn/ui zinc palette (🌙/☀️ toggle, respects `prefers-color-scheme`).

The site is auto-generated from `skills/manifest.json` on every push via GitHub Actions.

---

### 🐛 Fixes
- Docs site: action switching now correctly resets the skill list's visual state
- Docs site: purge → copy transition no longer generates invalid `ask copy all` commands

## v0.5.2
**Date**: March 13, 2026
**Theme**: Frictionless Copy — Scope Flags & USoT Clarity

### 🚀 What's New

**No more destination prompts when you know where you're copying:**

`ask copy` now accepts `--global` and `--local` flags to skip the destination prompt entirely.

```bash
ask copy claude --skill ask-code-reviewer --global      # straight to ~/.claude/skills/
ask copy universal --skill ask-laravel-mechanic --local  # straight to .agents/skills/
ask copy claude --skill ask-code-reviewer --overwrite   # overwrite without conflict prompt
```

**`--overwrite` / `-f`:** Skip the "already exists in USoT" conflict menu and overwrite directly. Ideal for update workflows.

**Smarter preview table:** When `--local` or `--global` is passed, the preview table now only shows the relevant path column — no more noise from the other scope.

**`universal` skips compatibility check:** Copying to `universal` no longer asks "this agent isn't listed, copy anyway?" — USoT accepts all skills by definition.

**`ask purge all` now tells you about USoT leftovers:**

```
✨ No ask-* skills found to purge in the selected agent(s).
💡 Found in USoT: ask-laravel-mechanic
   Run: ask purge universal to remove them.
```

### 🐛 What's Fixed
- `--global`/`--local` conflict error now fires before the preview table renders (not after a blank table)
- Scope prompt default could reference an invalid choice when only one scope was supported
- Copy failures (OSError) were silently ignored in the final summary — now shown as `X failed`
- `ask purge all` USoT hint was filtering by `ask-` prefix — now always scans all skills so nothing is missed
- Duplicate skill names suppressed in purge hint when the same skill exists in both local and global USoT

## v0.5.1
**Date**: March 12, 2026
**Theme**: Bug Fix Release — CLI Correctness & USoT Integrity

### 🐛 What's Fixed

**`ask create skill` was broken end-to-end:**
- Created `README.md` instead of `SKILL.md` — every new skill immediately failed `ask validate`
- Didn't scaffold `scripts/` or `tests/` directories — two more instant validation failures
- Offered `"reasoning"` and `"other"` as categories — both point to directories the skill registry never scans, making skills permanently undiscoverable. Fixed to `["coding", "planning", "tooling"]`.

**`ask sync` bypassed the Universal Source of Truth:**
- Previously wrote skills directly to each agent's folder, bypassing `.agents/skills/`. Synced skills were invisible to `ask update` and broke the symlink architecture introduced in v0.5.0. Now uses the same USoT-first, then-symlink pattern as `ask copy`.
- `ask sync` (without `all`) now works — the `all` argument is optional.

**`ask validate` showed an incorrect final count:**
- The "Result: X passed, Y failed" summary printed before the dependency check ran, so circular-dependency failures were never reflected in it.

**`ask copy` UX fixes:**
- `[yellow](exists)` markup in the preview table was accidentally stripped during a cleanup pass, removing the visual conflict warning.
- Single interactively-selected skill incorrectly displayed as `"Dependency"` in the preview table.
- `universal` agent was excluded from the compatibility list for single-skill selections.
- Conflict resolution replaced a confusing free-text prompt with a clear 4-option menu: **use existing / overwrite / rename / skip**.

**Other fixes:**
- `ask add-agent` tip referenced `bug-finder` (invalid) — fixed to `ask-bug-finder`.
- `ask purge` agent argument now validated at runtime instead of import time.

## v0.5.0
**Date**: March 11, 2026
**Theme**: Universal Source of Truth & Rule Generation

### 🌐 Universal Source of Truth (USoT)
Agent Skill Kit now pioneers the **Universal Source of Truth** for AI agent skills. As AI coding tools multiply (Cursor, Claude Code, Gemini, Antigravity), managing skills across all of them was becoming tedious.
- **`ask copy`**: Now intelligently copies the skill definition to a universal directory (`.agents/skills/`) and automatically deploys a symlink to the specific agent's folder (e.g. `.cursor/rules/`). Updates to the USoT instantly reflect across all your agents!
- **`ask purge`**: A brand new interactive command that allows you safely and rapidly delete `ask-*` tracking capabilities from selected legacy agent folders.

### 📜 Universal Rule Generation
Agents often use "Rules" (like `.cursorrules` or `CLAUDE.md`) to define passive repo constraints ("always use TypeScript", "no Tailwind"). ASK now manages these globally!
- **`ask rules compile`**: Simply place your rule snippets in `.agents/rules/` (`~/.agents/rules/` for global) and run this new command to instantly compile them into `.cursorrules`, `CLAUDE.md`, and `.agent/rules/rules.md`. Write your rules once, apply them everywhere.

## v0.4.2
**Date**: March 9, 2026
**Theme**: Claude Adapter Update & New Skills

### 🚀 Claude Adapter Update
- **`ask.adapters.claude`**: Updated the skill copying logic for Claude. It now expects and correctly handles the `skills/<skill-name>/SKILL.md` structure with YAML frontmatter, aligning Claude with the new "Gold Standard" skill architecture.

### 🛠️ New Skills & Manifest
- Added the **`ask-impact-sentinel`** skill.
- Updated the central `manifest.json` for skill routing.

## v0.4.1
**Date**: March 8, 2026
**Theme**: Safety First & Version Unification

### 🛡️ Safety Update: "Zero Auto-Commit"
We've overhauled the **`ask-commit-assistance`** skill (bumped to v1.1.0). This update introduces strict constraints that prevent any AI agent from executing `git commit` autonomously. 
- Agents will now review, scan for secrets, and stage files, but the final commit remains a manual user action.
- Added explicit `❌ NEVER AUTO-COMMIT` critical constraints.

### 📦 Project Unification
- Unified the package version to **v0.4.1** across `pyproject.toml`, adapters, and Homebrew formulae to resolve inconsistencies.

## v0.4.0
**Date**: March 7, 2026
**Theme**: Hierarchical Multi-Agent Systems (HMAS) & Orchestration

### 🧠 New Paradigm: Subagent Orchestration
We've introduced the concept of **Orchestrators** and **Subagents** to the Agent Skill Kit. This allows AI agents to bypass the context window limits of single-agent workflows by chunking tasks and delegating them to highly constrained parallel workers.

### 🛠️ New Skills
- **`ask-parallel-auditor`**: The premier Orchestrator skill. Chunks massive repositories and spawns parallel background subtasks inside isolated Git worktrees.
- **`ask-ast-mapper`**: A highly constrained, read-only Subagent. Generates lightweight JSON dependency maps to prevent parent orchestrators from burning tokens reading codebase structure.
- **`ask-context-janitor`**: An aggressive token-optimizing subagent. Summarizes massive logs, pull requests, and multi-agent audit outputs into strict Markdown/JSON executive summaries.

### 🛡️ Technical & Governance Updates
- **Validation Gates Enforced**: The new tooling skills strictly enforce the presence of `scripts/` and `tests/` directories to pass rigorous CI validation checks.
- **Token Schemas**: Leveraged the v2.0 token-optimized `<critical_constraints>` format to keep subagent prompts under 200 tokens.
- **Versioning**: Bumped package version to `0.4.0`.

---

## v0.3.1
**Date**: March 7, 2026
**Theme**: Tooling Updates

### 🛠️ Enhancements
- **`ask-shadcn-architect`**: Updated the skill instructions to natively support new `shadcn/cli v4` features. Agents are now instructed on how to use styling `--preset` flags, handle monorepo configurations with `--cwd`, and explicitly defer to official `shadcn/skills` for complex component implementation instead of generating them from scratch.
- **Versioning**: Bumped package version to `0.3.1`.

---

## v0.3.0

### 1. Model Context Protocol (MCP) Support
ASK is now compatible with the Model Context Protocol, allowing skills to be used directly by AI clients like Claude Desktop.
- **New Server**: `ask.mcp.server` exposes all skills as executable tools.
- **Tool Search**: New fuzzy search capability (`search_skills`) to find relevant skills dynamically.
- **Reference**: See `walkthrough.md` for configuration instructions.

### 2. "Gold Standard" Skill Architecture
We have redefined what a "Skill" is. Every skill now follows a strict, validation-enforced anatomy:
- **`SKILL.md`**: The brain. Contains optimized Frontmatter, Triggers, and Algorithmic Instructions.
- **`scripts/`**: The hands. Contains executable code (e.g., `validate.py`) for the skill to perform actions or verify results.
- **`assets/`**: The knowledge. Contains examples, checklists, and reference docs (Progressive Disclosure).
- **`tests/`**: The proof. Contains inputs and expected outputs for testing.

### 3. Execution & Validation Gates
- **`ask validate` CLI**: Updated to strictly enforce the new directory structure. It checks for the existence of `scripts/` and `tests/`.
- **Runtime Validation**: Skills now include a `<validation_gate>` step in their process, requiring agents to run a `validate.py` script to self-correct before finishing.

## 🛠️ Enhancements

- **Global Refactor**: All **33 skills** in the repository have been migrated to the new structure.
- **Cognitive Optimization**: 
  - `ask-owasp-security-review` (Pilot) and `ask-code-reviewer` have been rewritten with **Chain of Thought (CoT)** prompts and **Algorithmic Instructions** to reduce hallucinations and improve output quality.
- **GitHub Compatibility**: All `README.md` files have been preserved/restored to the root of each skill directory to ensure the repository remains browsable and documented on GitHub.
- **Versioning**: Bumped package version to `0.3.0`.

## 🐛 Fixes
- Fixed `ask-skill-creator` to generate the new folder structure automatically.
- Fixed inconsistent naming conventions (enforced `kebab-case`).

## 📋 Upgrade Guide
No manual action is required for existing skills; the migration script has already run.
To use the new MCP server:
1. Ensure you have `mcp` installed (`pip install mcp`).
2. Add the server config to your `claude_desktop_config.json`.
