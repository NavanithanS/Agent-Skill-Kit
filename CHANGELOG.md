# Changelog

## [0.10.2] - 2026-12-21

### Improvements
- **Skill text for current Claude models**: Two prompt audits against Claude Opus 5.5 cleaned up skill wording written for older models. Reasoning tags in visible output (`ask-code-reviewer`, `ask-solution-architect`), the standing "must delegate" rule in `ask-parallel-auditor`, pressure wording (`❌ NO / ✅ MUST`, "MUST IMMEDIATELY") and fixed output caps are gone. Constraint lists in more than a dozen skills are now plain rules with reasons. Bad/Good example markers stay.
- **Skills follow the project first**: `ask-project-memory`, `ask-adr-logger` and `ask-buildmaster` use the project's existing decision log, ADR folder or wiki before creating their own files. `ask-laravel-architect`, `ask-shadcn-architect` and `ask-shadcn-mechanic` follow the project's own instructions and design-system doc over their defaults.
- **Narrower triggers**: `ask-brainstorm` runs when you ask to brainstorm or the requirements are unclear, not before every creative task. `ask-impact-sentinel` runs its indexing review only when a change adds or changes a query. `ask-commit-assistance` and `ask-python-refactor` commit only when you ask. `ask-component-scaffolder` is for projects without Tailwind; shadcn projects use `ask-shadcn-architect`.
- **Clearer descriptions**: `ask-bug-finder`, `ask-python-refactor`, `ask-pdf-processing`, `ask-code-reviewer`, `ask-laravel-architect`, `ask-shadcn-mechanic`, `ask-conceptual-integrity-sentinel` and `ask-solution-architect` say what each does and when to use it.
- **Skill token limits**: `ask-impact-sentinel`, `ask-commit-assistance`, `ask-shadcn-mechanic` and `ask-wiki-init` are back under their token limits, so `ask skill lint` passes 41/41. impact-sentinel's indexing review now lives in `references/indexing-review.md`, and wiki-init's auto-ingestion in `resources/auto-ingestion.md`. Both load only when needed. No behaviour rules were removed.
- **`ask skill lint` style messages**: "we recommend", "you should" and "consider using" now say "state the rule plainly, with its reason" instead of "use ✅ MUST instead". The rules check accepts a `<critical_constraints>` block or a plain `## Rules` section. The README format example drops the ❌ NO / ✅ MUST markers.
- **Skill versions bumped**: Every skill whose text changed since 0.10.1 has a new patch version, so `ask update` offers the new text.

### Bug Fixes
- **Installed skills had two frontmatter blocks.** The universal adapter put its own block above the source block, and Claude Code reads only the first one. Installed skills now have one block with `name`, `description` and `version`.
- **Trigger phrases never reached Claude Code.** Claude Code picks skills by `description` and ignores `triggers:`. The Claude and universal adapters now add the triggers to the description as "Use for: …".
- **Audit routing pointed at a missing skill.** `ask-system-architect-prime`, `ask-conceptual-integrity-sentinel` and `ask-parallel-auditor` sent general repo audits to an `improve` skill that isn't in the library. They now point to each other and to `ask-owasp-security-review`.
- **`ask-docker-expert` contradicted itself.** The pinning rule and the template now agree (`node:24-alpine3.22`), and the obsolete Compose `version` line is gone.
- **CI: manifest check always failed.** `ask skill compile` stamped the current time into `skills/manifest.json`, so the "manifest is up to date" check saw a diff on every run. Compile now keeps the old timestamp when the skills haven't changed.
- **CI: Python 3.9 tests could not start.** `ubuntu-latest` moved to an image without Python 3.9. The test job is pinned to `ubuntu-24.04`.

### Removed
- **`ask-ast-mapper` and `ask-context-janitor`** are no longer in the library (41 skills, was 43). Copies you already installed stay where they are, and `ask update` skips them. Delete their folders by hand if you no longer want them. (`ask purge` removes every `ask-*` skill for an agent, not just these two.)

### Notes
- No CLI commands, flags, or skill formats changed.
- Run `ask update` after upgrading to get the new skill text and the single frontmatter block.

## [0.10.1] - 2026-10-04

### New Skills
- **`ask-ste-writing`**: Applies ~80% ASD-STE100 Simplified Technical English to agent prose (docs, runbooks, PR descriptions, summaries). Hard limits on sentence and paragraph length, verb forms and noun clusters, plus a plain-word table. Ships `scripts/check_ste.py`, a standard-library checker with unit tests.

### Improvements
- **`ask-explaining-code` 1.1.0**: Replaces the mandatory ASCII diagram with a format ladder (prose → ASCII/Mermaid diagram → self-contained HTML explainer; video only on request). Now also covers diffs, PRs and the agent's own changes. Depends on `ask-ste-writing` for its prose. Placeholder test replaced with trigger evals and a structural validator.
- **Docs**: Removed stale `workflows/` category mentions from `CLAUDE.md`, `GEMINI.md` and the wiki. `validate_category()` accepts only `coding`, `planning` and `tooling`.
- **README**: `ask update` documents that it does not install new dependencies. Install them with `ask copy`.

### Bug Fixes
- **Docs site: skill pages 404'd after v0.10.0.** The `plugins:` key in `_config.yml` replaced GitHub Pages' default plugin set, which dropped `jekyll-readme-index`. That plugin also skips READMEs with front matter, which every skill README gained in v0.10.0. Both are fixed, so `/skills/<category>/<name>/` URLs resolve again.
- **Docs site: duplicated page titles.** `jekyll-seo-tag` already appends "| Agent Skill Kit", so the front-matter suffix rendered it twice. `add_skill_frontmatter.py` no longer adds it.
- **Homebrew: wrong checksum source.** `scripts/update_homebrew.py` hashed a locally rebuilt sdist, which can differ byte-for-byte from the file on PyPI. It now reads the sdist sha256 from the PyPI JSON API. Its regexes replace only the first match, and it exits non-zero when nothing was replaced.
- **Homebrew: re-runs failed on an up-to-date tap.** The tap update treated "nothing to commit" as an error. It now succeeds.
- **Homebrew: v0.10.0 formula checksum corrected** in `agent-skill-kit.rb` and `Formula/agent-skill-kit.rb`.
- **README: Homebrew install.** Documents the `brew trust` step that current Homebrew requires for third-party taps, and how `PATH` shadowing can hide the Homebrew binary.

### Notes
- No CLI commands, flags, or skill formats changed. `ask copy ask-explaining-code` now also installs `ask-ste-writing`; this is the first skill in the library with a `depends_on`.

## [0.10.0] - 2026-09-05

### New Features
- **Documentation Site SEO**: Added `_config.yml`, enabling `jekyll-sitemap` so the site publishes a real `sitemap.xml` (previously 404). Sets explicit `url`/`baseurl` — required, since GitHub Pages had been auto-deriving `baseurl` and omitting it strips the `/Agent-Skill-Kit` prefix from every canonical URL.
- **Per-Skill Page Metadata**: New `scripts/add_skill_frontmatter.py` gives every skill README a unique `title` and `description` sourced from `skill.yaml`. Previously all ~400 published pages shared one meta description.
- **Skill Library Hub**: `scripts/generate_site.py` now generates `skills/README.md`, a crawlable index linking every skill page, plus a synced skill table in the root `README.md` between `<!-- SKILLS:START -->` / `<!-- SKILLS:END -->` markers.
- **Crawlable Docs Page**: The generated docs page gained canonical, Open Graph and Twitter tags plus a server-rendered skill index — from 162 to ~880 crawlable words with 42 real internal links.
- **LICENSE**: Added the MIT `LICENSE` file. The license was declared in `pyproject.toml` but absent from the repo, so GitHub reported the project as unlicensed.
- **Package URLs**: Added `[project.urls]` (Homepage, Documentation, Repository, Changelog, Issues) so the PyPI page links back to the docs and repo.
- **`CITATION.cff`**: Added machine-readable authorship metadata.

### Improvements
- **CI**: `ci.yml` now gates on `add_skill_frontmatter.py --check`, so a new skill cannot ship a page without search metadata. `docs.yml` runs the script itself before building.
- **README**: Restructured the opening to lead with what the tool does; release notes moved to this changelog.
- **`AGENTS.md`**: Documented the generated files that must not be hand-edited, and the publishing constraints.
- **Wiki**: Added `wiki/concepts/site-and-seo.md`; corrected `skills-catalog.md`, which had recorded `workflows/` as holding a skill.
- **`ask-wiki-init`**: Switched from Obsidian `[[wikilinks]]` to standard relative markdown links, matching the convention in `wiki/SCHEMA.md`.

### Bug Fixes
- **`ask --version`**: `ask/__init__.py` assigned a hardcoded string inside a `try`/`except PackageNotFoundError` that could never fire, leaving the imported `version()` unused. It now reads the installed distribution version, so `--version` can no longer drift from `pyproject.toml`.
- **Documentation commands**: Corrected `ask copy` examples that used a non-existent `--agent` flag. The agent is positional: `ask copy claude --skill <name>`.
- **`RELEASE_NOTES.md`**: The `v0.9.1` entry contained v0.9.0's content and date (May 24, 2026). Corrected both entries.
- **Category validation**: Removed `skills/workflows/skill-creator/`, which had no `skill.yaml` or `SKILL.md`, was never registered, and sat in a category `validate_category()` rejects. It duplicated `tooling/ask-skill-creator`. `CLAUDE.md` and `GEMINI.md` no longer list `workflows/` as a category.

### Notes
- No CLI commands, flags, or skill formats changed. Upgrading is safe and requires no migration.

## [0.9.1] - 2026-08-02

### New Features
- **New Skill**: Added `ask-wiki-init` (tooling) to automatically scaffold the LLM Wiki pattern and compounding knowledge base into any project.
- **New Skill**: Added `ask-hold-code` (planning) to enforce a strict planning-mode lock, preventing premature code generation before design approval.
- **`ask-impact-sentinel`**: Added a mandatory Database Indexing Review protocol. It now systematically audits unindexed queries and generates migration scripts.

### Improvements
- **`ask-commit-assistance`**: Updated (v1.3.0) to automate documentation audits. It will now automatically update `AGENTS.md` and `wiki/` documentation when scanning unstaged changes.
- **Skill Adapters**: Expanded sidecar resources payload to automatically copy `config`, `resources`, `references`, and `examples` directories alongside `SKILL.md`.

### Bug Fixes
- **`ask copy`**: Fixed a bug where sidecar resources (scripts, config) were forcefully overwritten ignoring the user's overwrite preference.
- **`AntigravityAdapter`**: Added an automatic legacy path migration (`.agent` -> `.agents` and `~/.gemini/antigravity` -> `~/.gemini/config`) to prevent data loss on older installations.

## [0.9.0] - 2026-05-24

### New Features
- **Remote Skill Registries**: Added `ask install <url>` to support cloning and parsing remote Git-backed skill repositories.
- **Interactive Diff Viewer**: Added a `[v]iew diff` option during conflict resolution in `ask copy`, `ask update`, and `ask install`.

### Improvements
- **Skill Parsing**: Hardened `skill_registry.py` to seamlessly parse skills inside flat, single-level directories (common in remote git repositories).
- **Skill Linting Constraints**: Token footprints of `ask-commit-assistance`, `ask-impact-sentinel`, and `ask-shadcn-mechanic` have been reduced to pass the stricter `ask skill lint` limits.

## [0.8.1] - 2026-04-11

### New Features
- **Documentation**: Added `AGENTS.md` and `GEMINI.md` to establish formal repository guidelines, architectural decisions, and project context.
- **`ask-commit-assistance`**: Updated (v1.2.0) to strictly check for release branches before allowing commit assistance workflows, halting if on a release branch.

## [0.8.0] - 2026-03-24

### New Features
- **New Skill**: Added `ask-shadcn-mechanic` to the coding skills repository. Designed to provide expert maintenance for shadcn/ui components, custom variants, and layout debugging out-of-the-box.
- **Skill Standardization**: Upgraded `ask-solution-architect` to follow the robust "Gold Standard" skill architecture, adding structured JSON/YAML configs, validation testing, and explicit READMEs.

### Improvements
- **Documentation**: Updated root README.md to feature the newest skills in their respective tables.

---
## [0.7.0] - 2026-03-17

### New Features
- **`ask copy` — Fuzzy skill name matching**: `--skill` now falls back to substring matching when an exact name isn't found. A single match auto-resolves with a dim hint; multiple matches show a numbered disambiguation prompt.
- **`ask copy` — Project stack detection**: Interactive mode sniffs `composer.json`, `package.json`, `pubspec.yaml`, and `requirements.txt`/`pyproject.toml` to detect Laravel, Vue, Next.js, React, Flutter, and FastAPI stacks, then surfaces relevant skills before the selection table.
- **`ask copy` — Upfront conflict scan**: All skills are pre-checked against the USoT before copying begins. A single batch prompt (`1 skip all / 2 overwrite all / 3 ask per skill`) replaces per-skill interruptions mid-copy.
- **`ask copy` — Search/filter in interactive skill list**: A search prompt appears before the numbered table; typing filters skills by name or description substring. Empty Enter shows all skills.

### Improvements
- **Terminal UI polish**: All 12 command files (`copy`, `wizard`, `sync`, `update`, `purge`, `create`, `add_agent`, `list_skills`, `validate`, `skill`, `remove`, `rules`) refreshed — emoji removed, pnpm-style `✓`/`✗`/`–` prefix output, dim summaries (`N copied · N skipped`), no panel borders.
- **`CLAUDE.md`**: Added project guidance file for Claude Code with architecture overview and command reference.
- **`instructions/`**: Added per-skill markdown docs for all 38 skills.

### Bug Fixes
- **`ask copy` preview table**: Path cells no longer have a trailing space when no conflict exists.
- **`_detect_stacks`**: Removed dead `"@vue/core"` npm package check (not a real package; `"vue"` check is sufficient).

## [0.6.0] - 2026-03-14

### 🚀 New Features
- **`ask wizard`**: Interactive guided workflow — choose copy, purge, sync, or update from a numbered-step UI. Multi-selects skills and agents, prompts for scope, and executes the selected action.
- **GitHub Pages docs site**: New site at `https://navanithans.github.io/Agent-Skill-Kit/docs/` featuring:
  - **Command Builder**: Interactive wizard for generating `ask copy` and `ask purge` commands with live output, multi-skill selection, agent compatibility filtering, dark mode, and one-click copy.
  - **Skill Browser**: Searchable, filterable table of all 38 skills with category badges, agent tags, and "+ Select" integration with the builder.
- **`scripts/generate_site.py`**: Static site generator — reads `skills/manifest.json` and outputs `docs/index.html` with full dark mode (shadcn/ui zinc palette).
- **`.github/workflows/docs.yml`**: GitHub Actions CI that auto-regenerates the docs site on every push to master.
- **`CLAUDE.md`**: Project guidance file for Claude Code with architecture overview and command reference.

### 🐛 Bug Fixes
- **Docs site**: `setAction()` now calls `renderSkillList()` on action switch — stale green checkboxes no longer persist after clearing selected skills.
- **Docs site**: `selectedAgent = 'all'` is now reset when switching purge → copy, preventing invalid `ask copy all --skill …` command generation.

### 🎨 Design
- Command Builder and Skill Browser badges follow shadcn/ui zinc palette: `rounded-md`, `font-semibold`, neutral zinc-100/zinc-900 backgrounds, zinc-200 borders.
- Agent pills updated from `rounded-full` to `rounded-md` throughout.
- Full dark mode using shadcn/ui zinc-950 (`#09090b`) page, zinc-900 cards, zinc-800 borders.

## [0.5.2] - 2026-03-13

### 🚀 New Features
- **`ask copy --global`**: New flag to copy directly to the global (user home) location without prompting for destination.
- **`ask copy --local`**: New flag to copy directly to the local (project) location without prompting for destination.
- **`ask copy --overwrite` / `-f`**: New flag to overwrite an existing skill in USoT without the conflict prompt.
- **`ask copy universal`**: Skips the compatibility warning — `universal` accepts all skills by definition.
- **Preview table**: Now shows only the relevant column (`Local` or `Global`) when a scope flag is passed.
- **`ask purge all` hint**: When no skills are found but the USoT contains skills, now shows their names and suggests `ask purge universal`.

### 🐛 Bug Fixes
- **`ask copy`**: `--global`/`--local` mutual exclusion guard now fires before the preview table renders (previously showed a malformed empty table first).
- **`ask copy`**: Scope prompt default was `"2"` even when only global scope was available — corrected to always match a valid choice.
- **`ask copy`**: Added guard for degenerate adapter configs where both local and global scopes are disabled.
- **`ask copy`**: `fail_count` now tracked and shown in the final summary (previously silent on OSError failures).
- **`ask purge all` hint**: USoT scan now always searches all skills regardless of `--all-skills` flag (previously missed non-`ask-` prefixed skills).
- **`ask purge all` hint**: Skill names deduplicated when same skill exists in both local and global USoT.

### 🧹 Cleanup
- Simplified skill type classification in preview table to a single expression.
- Fixed 5-space indentation inconsistency in copy loop print statements.
- Added `Optional[bool]` type annotations on `use_global`/`use_local` parameters.

## [0.5.1] - 2026-03-12

### 🐛 Bug Fixes
- **`ask create skill`**: Now scaffolds `SKILL.md` (not the deprecated `README.md`), and creates the required `scripts/` and `tests/` directories — new skills no longer fail `ask validate` immediately after creation.
- **`ask create skill` / `ask validate`**: Fixed category list — `"reasoning"` and `"other"` replaced with `"planning"` to match the actual `skills/` directory structure. Skills created under `"reasoning"` were silently undiscoverable.
- **`ask sync`**: Rewritten to route through the Universal Source of Truth (USoT) and symlink to each agent — matching the `ask copy` architecture. Previously bypassed USoT entirely, causing synced skills to be invisible to `ask update`.
- **`ask sync`**: `all` argument is now optional — `ask sync` works without arguments.
- **`ask validate`**: "Result" summary now prints after the dependency check so circular-dependency failures are included in the count.
- **`ask copy`**: Restored `[yellow](exists)` Rich markup in the preview table (was accidentally stripped during f-string cleanup).
- **`ask copy`**: Single skill selected interactively no longer displays as `"Dependency"` in the preview table.
- **`ask copy`**: `universal` agent now correctly shows as compatible with all skills in the agent selection table.
- **`ask copy`**: Conflict resolution replaced single free-text prompt with a 4-option menu: `use existing / overwrite / rename / skip`.
- **`ask purge`**: Agent argument validated at runtime (not import time); extracted `_collect_targets` helper to remove duplicate scan logic; added `--all-skills` flag.
- **`ask add-agent`**: Tip command now correctly references `ask-bug-finder` instead of the non-existent `bug-finder`.
- **Tests**: Updated stale `test_claude_transform` assertions to match the adapter's current frontmatter-only output format.

### 🧹 Cleanup
- Removed unused imports across 7 files (`pathlib.Path`, `yaml`, `os`, `typing.Optional`, `typing.Any`, `get_skill`, `get_skills_dir`, `get_agent_scopes`).

## [0.5.0] - 2026-03-11

### 🚀 New Features
- **Universal Source of Truth**: Added a new Universal Adapter allowing `.agents/skills/` to be the primary home for all skills.
- **Smart Symlinking**: `ask copy <agent>` now writes to the Universal Source of Truth and symlinks to the specific agent folder, keeping skills in sync across tools like Cursor and Claude Code.
- **Interactive Purge**: New `ask purge` command to cleanly interactive remove `ask-*` skills from selected agent directories.
- **Rule Generation**: New `ask rules compile` command to compile markdown files from `.agents/rules/` directly into `.cursorrules`, `CLAUDE.md`, and `.agent/rules/rules.md`.

## [0.4.2] - 2026-03-09

### New Features
- **Claude Adapter**: Updated the Claude skill adapter to use the new `skills/<skill-name>/SKILL.md` structure with YAML frontmatter.
- **Skills**: Added `ask-impact-sentinel` skill.
- **Skill Manifest**: Updated `manifest.json` with new skills.

## [0.4.1] - 2026-03-08

### 🛡️ Safety & Quality
- **ask-commit-assistance (v1.1.0)**: Strictly forbid autonomous commits. The agent must now hand over the final `git commit` command to the user.
- **Skill Standardization**: Restructured `ask-commit-assistance` to follow the v2.0 token-optimized format and `ask-skill-creator` guidelines.

### 🔄 Meta
- Unified project versioning across all core files to `0.4.1`.

## [0.2.0] - 2026-02-07

### 🚀 New Features

#### Skill Schema v2.0
- **Token Optimization**: 61.6% token reduction across all 33 skills (32K → 12K tokens)
- **New CLI Commands**: `ask skill lint`, `ask skill profile`, `ask skill compile`
- **Manifest Generation**: `skills/manifest.json` for skill routing with triggers

#### CI Governance
- **Skill Linter**: Enforces token limits (≤500 OK, 501-700 warning, >700 error)
- **GitHub Workflow**: `.github/workflows/skill-lint.yml` for automated checks

#### Developer Experience
- Schema specification in `docs/skill-schema.md`
- YAML frontmatter support with `triggers` array
- `<critical_constraints>` blocks for clear AI guidance

### 📦 Technical Changes
- Added `token_analyzer.py` for token counting (tiktoken)
- Enhanced `skill_registry.py` with frontmatter parsing
- New `skill.py` CLI command group

### 🔄 Skill Format Changes
All 33 skills rewritten to v2.0 schema:
- YAML frontmatter with triggers
- `<critical_constraints>` blocks with ❌/✅ patterns
- Removed verbose prose, focused on actionable guidance

---

## [0.4.0] - 2026-03-07

### 🚀 New Features

#### Hierarchical Multi-Agent Systems (HMAS) & Orchestration
Introduced the concept of Orchestrators and Subagents to the Agent Skill Kit. This bypasses the context window limits of single-agent workflows.

-   **`ask-parallel-auditor`**: The premier Orchestrator skill. Chunks repositories and delegates audits to parallel background subagents inside isolated Git worktrees.
-   **`ask-ast-mapper`**: A highly constrained, read-only Subagent. Generates lightweight JSON dependency maps to prevent parent orchestrators from burning tokens reading codebase structure.
-   **`ask-context-janitor`**: An aggressive token-optimizing subagent. Summarizes massive logs, pull requests, and parallel audit outputs into strict Markdown/JSON summaries.

### 📦 Technical Changes
- All meta-tooling skills now strictly enforce the presence of `scripts/` and `tests/` directories to pass validation gates.

---

## [0.1.6] - 2026-02-01

### 🚀 New Features

#### Skill Dependencies
- **Recursive Resolution:** `ask copy` now automatically installs dependencies defined in `skill.yaml`'s `depends_on` field.
- **Cycle Detection:** Intelligent circular dependency detection prevents infinite loops.
- **O(N) Performance:** Optimized resolution algorithm using in-memory caching.
- **Preview:** `ask copy` preview now clearly distinguishes between "Direct" (requested) and "Dependency" (auto-included) skills.

#### Configuration & UX
- **Config File:** Support for `~/.askconfig.yaml` to set default agents and preferences.
- **Verbose Mode:** Added `--verbose` flag for detailed logging.
- **Search command:** `ask list` now supports `--search` and filtering by category/agent.
- **Validate command:** New `ask validate` command to check skill integrity and dependency correctness.

### 🛡 Security & Quality
- **Safe Copy:** Improved conflict resolution (prompt to rename/skip) prevents accidental overwrites.
- **Input Validation:** Hardened `add-agent` against path traversal.
- **Error Handling:** Graceful handling of file permissions and malformed configs.

### 🐛 Fixes
- Fixed potential path traversal in `add-agent` command.
- Removed duplicate logging in `copy.py`.
- Improved error messages for "no skills found".

### 📦 Internal
- Refactored `skill_registry` for better performance.
- Comprehensive unit tests added for dependency logic.
