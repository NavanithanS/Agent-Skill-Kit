# Log

Append-only chronological record. Format: `## [YYYY-MM-DD] <action> | <subject>`

---

## [2026-04-06] ingest | Initial wiki creation

Bootstrap from codebase scan. Created: SCHEMA.md, overview.md, concepts/adapter-pattern.md, entities/skill.md, skills-catalog.md, index.md, log.md.

Sources: agents/base.py, ask/utils/skill_registry.py, CLAUDE.md, skills/** yaml inventory, agents/** adapter listing.

## [2026-04-11] ingest | Documented Release Protocol

Added `concepts/release-protocol.md` to ensure future agents update all hidden version references (Homebrew, init.py, etc.) during version bumps. Updated index.

## [2026-05-24] update | Added remote registries & diff viewer

Implemented `ask install <url>` to support remote Git-backed skill registries. Improved conflict resolution across CLI commands (`ask copy`, `ask update`, `ask install`) with an interactive `[v]iew diff` option. Hardened `skill_registry.py` to support scanning single-level directories for remote skills. Reduced token footprint of `ask-commit-assistance`, `ask-impact-sentinel`, and `ask-shadcn-mechanic` to satisfy linter constraints.

## [2026-05-30] update | Added `ask test` Layer 1 (trigger/collision audit)

Built the offline half of the skill eval harness. New `ask/utils/eval/` package with a pure-stdlib TF-IDF cosine ranker (`trigger_scorer.py`) and `ask/commands/test.py` exposing `ask test`. It audits each skill's `tests/evals.yaml` (`should_fire` prompts) against the whole library and flags **collisions** — similar skills competing for the same prompt — rather than claiming absolute routing accuracy, which is honestly framed as a lexical pre-screen (real accuracy is Layer 2's `--behavior`, still stubbed). Supports `--strict` (CI gate), `--json`, `--margin`, and per-skill scoping. Demo evals added to the laravel/vue architect+mechanic pairs; the audit correctly surfaces architect↔mechanic collisions. 7 new tests; suite 30→37. See `concepts/eval-harness.md`.

## [2026-05-30] update | Added `ask mcp serve` (MCP server, provider model)

Exposed the skill library to MCP-capable agents so they can discover/pull skills at runtime. Read-only *provider, not installer* design — no filesystem mutation. New `ask/utils/provider.py` (pure, testable: `list_skills_payload`/`search_skills_payload`/`get_skill_payload`), `ask/mcp_server.py` (thin FastMCP wrapper, `mcp` as optional `[mcp]` extra), and `ask/commands/mcp_cmd.py` (`ask mcp serve` / `tools` / `probe`). `search_skills` reuses the `ask test` TF-IDF index so search and trigger audit agree on skill topics. 8 new tests; suite 37→45. See `concepts/mcp-server.md`.

## [2026-07-15] update | Added `ask-wiki-init` and `ask-hold-code` skills

Created `ask-wiki-init` (tooling) to scaffold the LLM Wiki pattern and `ask-hold-code` (planning) to enforce a planning-mode lock. Refactored both to strictly follow the Gold Standard architecture from `ask-skill-creator` (extracted config, added identity/persona). Updated `README.md` to reflect 42 total skills.

## [2026-08-02] update | v0.9.1 Release: Database Indexing & Safe Copy Fix

Bumped version to 0.9.1. Enhanced `ask-impact-sentinel` with a mandatory Database Indexing Review protocol to systematically audit query paths and suggest migration scripts. Fixed a hardcoded `force=True` parameter in `ask copy` that violated the Safe Copy protocol when installing sidecar resources (`config/`, `scripts/`, etc.). Introduced a legacy path migration script for `AntigravityAdapter` to move old `.agent` installations to `.agents`.

## [2026-08-02] lint | Full wiki sync audit

Comprehensive lint pass auditing all wiki pages against codebase state at v0.9.1. Corrections:

- **skills-catalog.md**: Fixed coding count 25→26 (missing `ask-flutter-architect`). Removed duplicate `ask-parallel-auditor` row. Fixed tooling count 11→10. Added missing `workflows/` category with `skill-creator`. Updated date.
- **overview.md**: Rewrote to reflect v0.9.1 — added all 15 CLI commands, USoT mention, `workflows/` category, Antigravity local/global paths, accurate skill counts (42 total).
- **concepts/adapter-pattern.md**: Documented v0.9.1 sidecar resource expansion (10 resource types), legacy path migration (`.agent`→`.agents`, `~/.gemini/antigravity`→`~/.gemini/config`), `remove_skill()` and `install()` methods, dynamic loader `inspect.signature` detail, fixed broken link to non-existent `entities/skill-add-agent.md`.
- **entities/skill.md**: Added `workflows/` to category table, `evals.yaml` to Gold Standard structure, `config/` and `resources/` directories, `ask install` to lifecycle, updated date.
- **concepts/release-protocol.md**: Added `manifest.json` and `README.md` to version bump checklist.
- **[NEW] concepts/usot-pattern.md**: Created concept page for USoT + symlink architecture — the core pattern since v0.5.0 that was entirely undocumented.
- **index.md**: Added `usot-pattern.md` entry, updated skill count references, added missing `llm-wiki.md` link, and significantly expanded the context descriptions for all listed files.
- **llm-wiki.md**: Added missing YAML frontmatter and contextualized introduction per schema.
- **SCHEMA.md**: Removed reference to non-existent `decisions/` directory in directory layout.

Sources: agents/base.py, agents/antigravity/adapter.py, ask/commands/copy.py, ask/utils/filesystem.py, ask/cli.py, skills/** directory listing, CHANGELOG.md, pyproject.toml.


## [2026-09-05] update | Search discoverability: Pages config, SEO metadata, generated docs

Implemented Phases 1–3 of the search-visibility plan after an audit found **zero pages indexed by Google** on both `github.com/NavanithanS/Agent-Skill-Kit` and `navanithans.github.io` (verified with live `site:` queries in a browser; search APIs silently ignore the `site:` operator). The repo also had `repositoryTopics: null`, `licenseInfo: null`, and no `_config.yml`, so Jekyll was publishing all ~400 markdown files with one shared meta description.

Changes:

- **[NEW] `_config.yml`** — enables `jekyll-sitemap` (site had no `sitemap.xml`), sets explicit `url`/`baseurl` (required: Pages previously auto-derived `baseurl`, and omitting it would strip `/Agent-Skill-Kit` from every canonical), carries `google_site_verification`, and excludes 27 paths. Exclusions cover agent instruction files, `wiki/`, source dirs, per-skill `tests|scripts|assets|resources|reference|references`, and `SKILL.md` (which duplicated each skill's `README.md` page at `/SKILL`).
- **[NEW] `scripts/add_skill_frontmatter.py`** — gives all 42 skill READMEs a unique `title:` and ≤155-char `description:` from `skill.yaml`. Guards: skips any README that serves as a skill's `_instruction_file` (no `SKILL.md`), since adapters deploy that file to agents; humanizes slug-like H1s; strips redundant `Ask ` prefixes; restores acronyms.
- **`scripts/generate_site.py`** — added canonical/OG/Twitter/verification tags to the generated `<head>`, plus a server-rendered static skill index (docs page went from **162 → 880** crawlable words with 42 real internal links). New `generate_skill_index()` writes `skills/README.md` as a crawlable hub; new `sync_readme_table()` maintains the README table between `SKILLS:START/END` markers.
- **[NEW] `LICENSE`** (MIT — was declared in `pyproject.toml` but absent, so GitHub reported no license, blocking directory submissions), **`CITATION.cff`**, **`robots.txt`**.
- **`pyproject.toml`** — added `[project.urls]` (PyPI is the only page-1 result for the brand phrase and linked nowhere: `home_page: None`, `project_urls: None`), author email, expanded keywords.
- **`README.md`** — restructured opening (changelog moved below the fold; content verified preserved in `CHANGELOG.md`), added the generated 42-row skill table.
- **`.github/workflows/docs.yml`** — now commits `skills/README.md` and `README.md`. The existing `[skip ci]` prevents the `skills/**` trigger from looping.
- **4 new skill READMEs** — `ask-owasp-security-review`, `ask-hold-code`, `ask-smart-booking-test`, `ask-wiki-init` had none.
- **[NEW] `concepts/site-and-seo.md`**, indexed in `index.md`.

Corrections to existing wiki content:

- **skills-catalog.md**: `workflows/` was recorded as holding 1 skill (`skill-creator`). It holds **none** — that directory has no `skill.yaml` and no `SKILL.md`, is not registered by `SkillRegistry`, and is absent from `manifest.json` (42, not 43). Marked superseded; the directory remains unresolved (delete or promote).

Bugs found and fixed during review (two reviewer passes plus an independent code review):

- **`generate_site.py` had a backslash inside an f-string expression** — a hard `SyntaxError` on Python 3.9–3.11, which `ci.yml` tests and `requires-python` declares. Both scripts now verified compiling *and running* on 3.9/3.10/3.11/3.12.
- **Front matter destroyed repo content.** An earlier revision truncated any `description` over 155 chars *in the file*, silently dropping a sentence from `ask-effective-llm-coder`, `ask-shadcn-mechanic`, `ask-brainstorm` and `ask-solution-architect`. Restored from HEAD; the script now only fills an *absent* description, since 155 is a display limit, not a storage limit.
- **The agent-list suffix was appended before truncation**, so it was clipped first — 19 generated descriptions ended in a dangling `… For Antigravity, Gemini CLI, Claude…`. The suffix is now appended only when the whole string fits.
- **`sync_readme_table`'s failure was silent** — its boolean return was discarded while `docs.yml` committed `README.md` unconditionally, so a removed marker would ship a stale table behind a green build. Now exits non-zero (verified).
- **`--check` was documented "for CI" but no workflow ran it.** Wired into `ci.yml`; `docs.yml` now also runs the script itself so a newly added skill gets metadata automatically.
- Smaller: empty-description produced a malformed `". For Claude Code."`; `rstrip('.')` was a no-op on descriptions ending `…"dead code."`, yielding `.".`; folded YAML newlines could break the markdown table; README marker ordering was unguarded; `str.title()` lowercased acronyms (`Ast Mapper`).

Method note: the first content-preservation check excluded the `description` field as "intentionally changed", which is exactly why the data loss above went unnoticed for two passes. The check now covers every field.

Verification: `ask validate` 42/42 · `pytest` 47/47 · `python -m build` OK · generators idempotent · all 42 READMEs carry a unique title and valid description · non-description front-matter keys and README bodies byte-identical to HEAD.

Not done (requires owner action): Search Console verification, GitHub topics/description, social preview image, PyPI release.

Sources: _config.yml, scripts/generate_site.py, scripts/add_skill_frontmatter.py, ask/utils/skill_registry.py, agents/*/adapter.py, .github/workflows/{docs,ci,release}.yml, pyproject.toml, live Google SERPs.

## [2026-09-05] update | v0.10.0 Release: Making the Library Findable

Version bumped 0.9.1 → 0.10.0. Chosen over a patch bump because the release adds a subsystem (Jekyll/SEO site generation, front-matter tooling, a CI gate) rather than fixing behaviour; PyPI versions cannot be reused, so under-numbering is the harder error to undo. No CLI commands, flags or skill formats changed — upgrading needs no migration.

Files bumped: `pyproject.toml`, `CITATION.cff`, `agent-skill-kit.rb` (url + version + test assertion), `Formula/agent-skill-kit.rb`, `wiki/overview.md`, `wiki/index.md`. Written: `CHANGELOG.md` [0.10.0], `RELEASE_NOTES.md` v0.10.0, `TWEET.md`.

Two pre-existing defects fixed as part of the release:

- **`ask/__init__.py` version drift.** The file assigned a hardcoded `__version__` *inside* a `try:` / `except PackageNotFoundError:` block — the literal can never raise, so the branch was dead and the imported `version()` was unused. `ask --version` was therefore a hand-synced string, exactly the drift the release protocol was written to police. Now reads `importlib.metadata.version("agent-skill-kit")`; verified reporting `0.10.0` after `pip install -e .`. `__author__` also corrected from `"Nava"` to `"Navanithan S"` for consistency with `CITATION.cff` and `pyproject.toml`.
- **`RELEASE_NOTES.md` was off by one release.** Its `## v0.9.1` section carried v0.9.0's content and date (May 24, 2026 — Remote Registries & Diff Viewer), while `CHANGELOG.md` correctly dated 0.9.1 to 2026-08-02. Renamed that section to v0.9.0 and wrote a correct v0.9.1 entry from the changelog, with a `> **Corrected:**` note. Heading sequence now matches CHANGELOG with no duplicates or gaps.

`concepts/release-protocol.md` updated from what following it actually revealed: `ask/__init__.py` no longer needs a manual bump (with a warning not to reintroduce the hardcode), `CITATION.cff`, `TWEET.md` and the two wiki version references added to the checklist, the README skill table marked generated, a note that hits in CHANGELOG/RELEASE_NOTES/log are history and must not be rewritten, and a Publishing section recording that `release.yml` automates PyPI + the Homebrew tap on `release: published` — so a release is tagged, never `twine`d by hand.

Sources: pyproject.toml, ask/__init__.py, ask/cli.py, agent-skill-kit.rb, Formula/agent-skill-kit.rb, CHANGELOG.md, RELEASE_NOTES.md, .github/workflows/release.yml, skills/manifest.json.

## [2026-09-05] update | Fix: `plugins:` in _config.yml dropped GitHub Pages defaults

The v0.10.0 `_config.yml` listed only `jekyll-sitemap` and `jekyll-seo-tag` under `plugins:`. On GitHub Pages that key **replaces** the default plugin set rather than extending it, so `jekyll-readme-index` was silently dropped and `README.md` stopped rendering as each directory's `index.html`.

Live effect: `/skills/<category>/<skill>/` returned 404 while `/skills/<category>/<skill>/README.html` returned 200 — breaking roughly 127 internal links across the README skill table, the generated `skills/README.md` hub, and the docs static index. `jekyll-titles-from-headings` and `jekyll-relative-links` were dropped the same way.

The failure was not obvious because the parts that were checked all passed: `sitemap.xml` returned 200, canonicals carried the correct `/Agent-Skill-Kit` prefix, and the excluded junk pages 404'd as intended. The tell was the sitemap listing `.../README.html` rather than the clean directory URL.

Fix: `_config.yml` now lists all nine GitHub Pages defaults alongside the two opt-ins, with a warning comment. `concepts/site-and-seo.md` gained a section documenting the replace-not-extend semantics.

Root cause of the miss: the config could not be validated locally (no Jekyll toolchain), and the post-deploy verification checked sitemap/canonical/exclusions but never asserted that a generated internal link actually resolved. Link resolution is now part of the documented verification step.

Sources: _config.yml, live navanithans.github.io/Agent-Skill-Kit responses, sitemap.xml.

## [2026-09-05] update | Fix (part 2): readme_index must allow front matter

Restoring the GitHub Pages default plugin list did **not** fix the 404s on `/skills/<category>/<skill>/`. Pages rebuilt cleanly (build `1cbfd6a5`, status `built`, no error) and the URLs still 404'd with 43 `README.html` entries in the sitemap.

Actual root cause: `jekyll-readme-index` skips any `README.md` carrying YAML front matter — its documented default. Every skill README gained front matter in v0.10.0 for per-page titles and descriptions, so the plugin ignored all 42.

Two independent conditions had been making the clean URLs work, and the v0.10.0 SEO work broke both simultaneously:

1. No `_config.yml` existed, so the Pages default plugins (including `jekyll-readme-index`) were active — broken by adding a `plugins:` list.
2. Skill READMEs had no front matter, so the plugin processed them — broken by adding `title:`/`description:`.

Fixing only the first left the second violated, which is why the earlier fix appeared to fail. `_config.yml` now sets `readme_index: {with_frontmatter: true}` alongside the restored plugin list; both keys are required and neither is sufficient alone.

Diagnostic note: the first fix was pushed and verified as *deployed* (Pages API build status + `Last-Modified` matching the build) before concluding it was ineffective, rather than assuming a propagation delay. That distinction is what isolated the second cause.

Sources: _config.yml, jekyll-readme-index documented defaults, GitHub Pages builds API, live sitemap.xml.

## [2026-09-05] update | Search Console verified, sitemap accepted — Day-0 baseline recorded

The technical SEO track from the discoverability audit is complete and verified against the live site.

Verified live:
- `/skills/<category>/<skill>/` returns 200 (clean directory URLs, `jekyll-readme-index` working with front matter)
- `sitemap.xml` returns 200 `application/xml`, well-formed `urlset`, 50 entries, 0 duplicates, all correctly prefixed, 0 `README.html` entries
- Per-page `<title>` and `<meta description>` unique per skill; titles no longer duplicate the product name
- `CLAUDE.md`, `AGENTS.md`, `TWEET.md` and duplicate `SKILL` pages all 404 as intended
- Search Console ownership verified via HTML file at the property root; sitemap submitted and accepted

Two false alarms worth recording, both caused by a **leading slash** against a path-scoped property (`https://navanithans.github.io/Agent-Skill-Kit/`), which resolves to the host root — a path this project does not control and which 404s:

- HTML verification file reported "not found in the required location" when it was live and byte-correct. Actual cause was a race: the file went live at 01:46:55 GMT and Verify was clicked at 01:47:54, inside GitHub's `max-age=600` CDN window, so Google's fetcher saw a cached 404. Retrying after propagation succeeded.
- Sitemap reported "Couldn't fetch" when submitted as `/sitemap.xml`. Resubmitting as `sitemap.xml` (no leading slash) succeeded.

**Rule for this property: never use a leading slash in Search Console inputs.** The field is already prefixed with the property URL.

Day-0 baseline (2026-09-05, for measuring the 30/60/90 targets):

| Metric | Value |
|---|---|
| Google pages indexed | 0 |
| Sitemap URLs submitted | 50 |
| GitHub stars / forks | 1 / 1 |
| GitHub topics | 11 (added same day) |
| GitHub traffic, 14d | 8 views / 7 uniques |
| License detected | MIT (was: none) |

**Phase 1 of the audit is complete as of this date.** Repository description rewritten (was the keyword-free tagline "Create once. Share across agents"), `homepageUrl` repointed from `/docs/` to the root landing page, MIT `LICENSE` detected, and 11 topics added: `agent-skills`, `ai-agents`, `claude-code`, `cli`, `codex`, `cursor`, `developer-tools`, `gemini-cli`, `mcp`, `python`, `skill-management`.

Topics matter disproportionately here because Search Console cannot cover `github.com` — the repository can only be reached by crawlers through inbound links, and GitHub topic hubs are the most heavily crawled source available. `topic:agent-skills` alone indexes over 21,000 repositories.

Gotcha for future runs: `gh api -f 'names[]=...'` must be **single-quoted** in zsh, which otherwise treats `[]` as a glob and fails with `no matches found` before `gh` is invoked. The `--input -` heredoc form avoids the problem entirely and is preferred.

Remaining from the audit: Phase 6 (directory and awesome-list submissions, now unblocked by the license), the differentiator content of Phase 5, and the Day-30 gate that decides the naming question (T-2.4).

Sources: live navanithans.github.io responses, Google Search Console, GitHub repo + traffic APIs.

## [2026-09-05] update | Homebrew release path repaired

The `homebrew-update` job had failed silently since **2026-04-11** (last successful tap commit: v0.8.1), so `brew install agent-skill-kit` served **0.8.1** while PyPI served 0.10.0 — through three releases, with the README advertising Homebrew as the recommended install.

Three distinct defects, only the first of which produced an error message:

1. **Expired credential.** `secrets.TAP_GITHUB_TOKEN` (a PAT set 2026-02-07) failed tap checkout with `Bad credentials`. Owner action; not yet resolved.
2. **Checksum sourced from the wrong artifact.** `update_homebrew.py` hashed a locally rebuilt `dist/` tarball, but `homebrew-update` runs `python -m build` in a *separate job* from the one that uploaded to PyPI. Python sdists embed mtimes, so the two tarballs can differ byte-for-byte and the formula would pin a hash Homebrew can never match. Now reads the sdist digest from the PyPI JSON API (with retries for CDN lag), which is authoritative because that is the file Homebrew downloads. The rebuild step was removed from `release.yml`; a local `dist/` is now only cross-checked and reported, never authoritative.
3. **Unbounded regexes.** `re.sub(r'url\s+"[^"]+"', …)` and the `sha256` equivalent had no `count=1`, so they rewrote *every* match. Harmless against the tap's current resource-free formula, but verified destructive against a formula with `resource` blocks: all 7 distinct hashes collapsed to one. Now `re.subn(..., count=1)`, and a zero-replacement result exits non-zero rather than pushing an unchanged formula — the silent no-op that let the tap sit at 0.8.1.

4. **An already-current tap counted as failure.** `git_commit_push` ran `git commit` unconditionally, and that exits non-zero with nothing staged — so re-running the job, or republishing the same version, failed even with a working token and a correct formula. It now checks `git diff --cached --quiet` first and treats "nothing to commit" as success (verified: exit 0, tap untouched).

Tap manually brought to 0.10.0 (commit `7e917775`) after verifying the formula hash against the actual downloaded tarball.

Note on testing: re-running a *past* workflow run executes the code from that run's commit, so it cannot exercise these fixes. The repaired pipeline is first exercised end-to-end at the next release.

**Separate discovery — the documented install path is broken for all new users.** Current Homebrew refuses third-party taps until explicitly trusted: `Refusing to load formula … from untrusted tap`. The README now leads with PyPI, documents the required `brew trust` step, and warns about `PATH` shadowing (a conda/virtualenv `pip` install masks the Homebrew binary, which produced a false-positive `ask --version` of 0.10.0 while brew actually had 0.1.5 installed).

Verification note: `ask --version` is not sufficient to test a Homebrew install. Use `type -a ask` and the explicit `/opt/homebrew/bin/ask`.

Sources: .github/workflows/release.yml, scripts/update_homebrew.py, tap repo commit history, PyPI JSON API, live brew behaviour.

## [2026-10-04] ingest | Karpathy post on understanding LLM output → ask-ste-writing + explaining-code 1.1.0

Ingested Karpathy's post ranking output formats for understanding agent work (STE prose < diagrams < HTML < video) and an ASD-STE100 overview sheet.

- New skill `coding/ask-ste-writing` (80% STE rules + `scripts/check_ste.py`, 8 unit tests).
- `ask-explaining-code` 1.1.0: format ladder, HTML explainer style, scope widened to diffs and agent changes, `depends_on: [ask-ste-writing]`. Both skills under 500 tokens.
- First trigger-eval files for both skills. The initial audit exposed routing gaps; descriptions and triggers were fixed, not the prompts. Now 10/10 routed, 2 contested.
- Fixed stale `workflows/` category in `CLAUDE.md`, `GEMINI.md`, `overview.md`, `skills-catalog.md`, `entities/skill.md`. Counts now 43 (coding 27).
- New page: [concepts/output-formats.md](concepts/output-formats.md).

Sources: Karpathy X post, ASD-STE100 overview image, `ask/utils/validators.py`, `ask/utils/eval/trigger_scorer.py`.

## [2026-10-04] lint | Impact + code review of the STE / explainer change

- Found: `ask update` and MCP `get_skill` do not resolve `depends_on`. This change adds the first real dependency. Fixed in content (key STE limits inline in `ask-explaining-code`); documented the gap in `entities/skill.md`. The code fix in `update.py` is open.
- Fixed `check_ste.py` false positives: `~~~` fences and headings without blank lines around them.
- Fixed the hand-written README "Coding Skills" table (stale explaining-code row, missing ste-writing row).

## [2026-10-04] update | v0.10.1 release prep

Version bumped 0.10.0 → 0.10.1 (patch). This follows the 0.9.1 precedent of shipping new skills in a patch. No CLI commands, flags or skill formats changed.

Files bumped: `pyproject.toml`, `CITATION.cff`, `wiki/overview.md`, `wiki/index.md`. Written: `CHANGELOG.md` [0.10.1] (includes the post-0.10.0 site and Homebrew fixes), `RELEASE_NOTES.md` v0.10.1, `TWEET.md`, and a README note that `ask update` does not install new dependencies.

Not bumped yet: `agent-skill-kit.rb` and `Formula/agent-skill-kit.rb`. The sdist sha256 exists only after the PyPI upload. Bump url, version, test assertion and sha256 after publish, using the curl command in `concepts/release-protocol.md`.

Verified: `ask --version` reports 0.10.1 after `pip install -e .`, `python -m build` succeeds, 47 tests pass, `ask validate` passes 43/43.

Open: `PUBLISHING.md` says to tag `vX.Y.Z`, but existing tags have no `v` (`0.10.0`, `0.9.1`).

## [2026-10-04] update | v0.10.1 published

- PR #1 merged. Tag `0.10.1` and GitHub release published. The `pypi-publish` job succeeded.
- `homebrew-update` failed: tap checkout worked, but the push returned **403**, so `TAP_GITHUB_TOKEN` has read access and no write access. Owner action: give it `Contents: Read and write` on the tap repo.
- Tap updated by hand with `update_homebrew.py --tap ~/development/homebrew-Agent-Skill-Kit --push`. Before the push, the sha256 `794de51f…` was checked against the sdist downloaded from PyPI.
- Repo copies `agent-skill-kit.rb` and `Formula/agent-skill-kit.rb` bumped to 0.10.1 with the same sha256.
- The PR's "Skill Lint" check failed on 4 skills that were already over the limit (commit-assistance, impact-sentinel, shadcn-mechanic, wiki-init). It has failed on master since 2026-09-05.

## [2026-12-09] update | Claude install: one frontmatter block, triggers in description
- `agents/base.py`: new `render_frontmatter()` / `strip_frontmatter()`. The Claude and universal adapters use them, so an installed SKILL.md has one frontmatter block (`name`, `description`, `version`). Before this, the universal adapter added its block above the source block, and Claude Code read only the first one.
- Claude Code routes a skill by `description` and ignores `triggers:`. The phrases are now added to the description as "Use for: …". Whitespace is collapsed, so a `>` folded description stays on one line. Quotes are escaped.
- Skill text cleanups ported from a prompt audit:
  - code-reviewer: no `<thinking>` tags.
  - impact-sentinel: 8 rules cut to 3.
  - skill-creator: no MUST style.
  - wiki-init: plain step 5 wording.
  - commit-assistance: commits only when the user asks.
  - component-scaffolder and adr-logger: script paths relative to the skill.
  - New descriptions for code-reviewer, laravel-architect, shadcn-mechanic, conceptual-integrity-sentinel and solution-architect.
  - shadcn-mechanic: duplicate frontmatter block in the source removed.
- Tests: 3 new adapter tests (50 passed). `ask validate` 43/43. `ask skill lint`: the same 4 skills over the token limit as before.

## [2026-12-09] update | Second prompt audit (target Claude Opus 5.5)
- solution-architect: no `<process>` reasoning tags in output and no "restart generation" rule. Instructions to write out reasoning can be refused on current models.
- parallel-auditor: no standing "must delegate" rule and no "your context window will fail" claim. It delegates only when the target splits into large independent chunks, with low spawn counts.
- effective-llm-coder: plan, "tenacity" and "verify until complete" lines removed; kept "read the error before trying an alternative".
- docker-expert: pinning rule and template now agree (`node:24-alpine3.22`); obsolete Compose `version` line removed.
- impact-sentinel: indexing review runs when a change adds or changes a query, not for every module.
- wiki-init, context-janitor, project-memory, code-reviewer, shadcn-architect: plain wording; janitor drops its 10-line summary cap; code-reviewer asks for every issue with severity and confidence.
- skill-creator and skill-capture: templates give each rule its reason instead of `NEVER` / `❌ NO / ✅ MUST`.
- python-refactor: commits only when the user asks (matches commit-assistance).
- component-scaffolder: scoped to projects without Tailwind; shadcn projects use ask-shadcn-architect.
- Tests 64 passed. `ask validate` 43/43. `ask skill lint` 39/43: wiki-init still over its limit (it was before), and skill-creator is 1032 tokens against a 1000 recommendation (warning only).

## [2026-12-09] update | Prompt audit follow-up: routing, decision logs, plain constraints
- Repo-audit routing: system-architect-prime (architecture score and Burn List), conceptual-integrity-sentinel (dead code and abstraction bloat) and parallel-auditor (explicit parallel or chunked audits only) now have narrow descriptions and triggers and point general repo audits to `improve`. Their descriptions changed in both `skill.yaml` and SKILL.md.
- brainstorm: no longer "required before any creative work"; used when the user asks to brainstorm or the requirements are unclear.
- Decision logs: project-memory, adr-logger and buildmaster use the project's existing decision log, ADR folder or wiki when it has one, and fall back to their own files otherwise.
- Project conventions first: laravel-architect, shadcn-architect and shadcn-mechanic follow the project's own instructions or design-system doc over their defaults. shadcn-architect reads theme colors from the project theme (Tailwind v4 `@theme` or tailwind.config.js).
- `❌ NO / ✅ MUST` constraint markers rewritten as plain statements in adr-logger, readme-gardener, component-scaffolder, buildmaster, system-architect-prime, unit-test-generation, bug-finder, explaining-code, conceptual-integrity-sentinel, shadcn-mechanic, shadcn-architect and smart-booking-test. Bad/Good example markers kept.
- owasp-security-review: "no false positives" becomes evidence plus confidence, with unconfirmed findings listed separately. smart-booking-test: persona line removed. laravel-architect: `$dates` marked legacy-driver only. unit-test-generation: mocks unless the project says a suite runs against a real service.
- wiki-init: Deep Auto-Ingestion moved to `resources/auto-ingestion.md` (already excluded from the site); SKILL.md is 683 tokens, under its 700 limit.
- Tests 64 passed. `ask validate` 43/43. `ask skill lint` 40/43: commit-assistance, impact-sentinel and shadcn-mechanic over the limit (all three were before). `ask test`: no miss or collision involves a changed description.

## [2026-12-09] update | Token limits: commit-assistance, impact-sentinel, shadcn-mechanic
- impact-sentinel: the indexing review procedure, output table and migration example moved to `references/indexing-review.md`. SKILL.md keeps the 3 rules, the heuristics and a short core protocol, and says to read the reference when a change touches a query. The before/after code example is gone; its lesson (prefer additive changes to a shared function) is one line in the core protocol.
- commit-assistance: each rule stated once. The constraints hold the rules, the workflow holds only the order of steps, and the `<commands>` and `<safety_scan>` blocks were folded into the workflow. Still commits only when the user asks.
- shadcn-mechanic: wording tightened ("flawless", "perfectly", "carefully" dropped); no behaviour rule removed.
- Tests 64 passed. `ask validate` 43/43. `ask skill lint` 43/43 (warnings only).

## [2026-12-09] fix | Skill Lint CI: manifest check could never pass
- `ask skill compile` wrote the current time into `generated`, and CI fails on any `skills/manifest.json` diff after compiling, so the "Check skill token limits" job failed on every run (master too). Compile now keeps the old `generated` value when nothing else in the manifest changed. Test: `tests/test_cli.py::test_skill_compile_keeps_timestamp_when_unchanged`.
- Also recompiled the manifest for this PR's description and trigger changes.

## [2026-12-10] sync | Skill bodies synced from installed copies; ast-mapper and context-janitor removed
- 26 SKILL.md bodies copied back from the installed copies (~/.agents/skills), keeping each skill's frontmatter, so `ask copy` no longer reverts their cleanups.
- Prompt-audit fixes: refactoring-readability (routine refactors no longer wait for approval), smart-booking-test (normal-case imperatives), impact-sentinel (trigger text moved into description and triggers).
- Removed ask-ast-mapper and ask-context-janitor; they are now kept as local subagents. parallel-auditor no longer points to context-janitor. Manifest, skill index, README table and site regenerated (41 skills).

## [2026-12-10] update | Linter stops suggesting MUST boosters
- `ask/utils/token_analyzer.py`: the "we recommend", "you should" and "consider using" messages now say "state the rule plainly, with its reason". They used to say "use ✅ MUST instead", which pushed new skills back to the wording removed in PR #3.
- The rules check passes with a `<critical_constraints>` block or a `## Rules` heading. Message: "Missing rules section".
- README SKILL.md format example uses plain rules. Two new tests in `tests/test_token_analyzer.py`.
- Tests 65 passed. `ask skill lint` 41/41.

## [2026-12-19] update | Prompt audit: stale facts and generic steps removed
- CLAUDE.md: corrected adapter loading (the scan is in `agent_registry.py`), the safe copy protocol (no backup is made) and token limits (one default plus overrides by name). Added the `ask-` name prefix. Wiki rules are now plain, with a narrower update trigger.
- ask-add-agent (SKILL.md and README): removed the registration steps for `filesystem.py` and `copy.py`, which no longer exist. It now starts from `ask add-agent`, and the template uses `render_frontmatter()`.
- ask-skill-creator: default lint limits (500/700), the full agent list, and `ask skill compile` for the manifest.
- Generic or repeated text removed from bug-finder, effective-llm-coder and parallel-auditor. explaining-code: the answer structure is now optional by part.
- Known gap: `ask add-agent` strips the leading dot from the paths it is given (`lstrip("./")` in `ask/commands/add_agent.py`), so `.windsurf/rules` becomes `windsurf/rules`. The skill says to check `target_dir`.

## [2026-12-21] update | Prompt audit leftovers
- security-sentinel: the three "✅ MUST" rules are plain rules with reasons (check before commit or deploy; stop and warn on a secret; require parameterized queries). smart-booking-test: `target_url` input says "find the route in the code".
- Audit routing: system-architect-prime, conceptual-integrity-sentinel and parallel-auditor pointed general repo audits to `improve`, which is not in the library (and so never installed by `ask copy`). They now point to real skills: architecture score → system-architect-prime, dead code and bloat → conceptual-integrity-sentinel, security → owasp-security-review, parallel only on request → parallel-auditor. Changed in both `skill.yaml` and SKILL.md.
- bug-finder, python-refactor, pdf-processing: new descriptions that say what the skill does, when to use it and what it is not for. bug-finder and python-refactor README front matter updated by hand (the frontmatter script does not rewrite an existing description).
- Note for `ask test`: the scorer is TF-IDF with no stop words, so filler words in a description ("it", "the", "this", "a", "files") pull unrelated prompts toward it. The first bug-finder draft stole an explaining-code prompt and an ste-writing prompt this way.
- Tests 51 passed, 1 skipped. `ask validate` 41/41. `ask skill lint` 41/41. `ask test`: no prompt changed owner; one ste-writing miss became contested (22 clear, 3 contested, 5 miss, was 22/2/6).

## [2026-12-21] update | v0.10.2 release prep
Version bumped 0.10.1 → 0.10.2 (patch). No CLI commands, flags or skill formats changed. Covers PR #3 (adapter frontmatter fix and prompt audits), the Dec 10 skill sync and skill removals, PR #5 (linter wording) and PR #6 (audit leftovers).

- Files bumped: `pyproject.toml`, `CITATION.cff`, `wiki/overview.md`, `wiki/index.md`. Skill counts in the wiki corrected to 41 (tooling 8) after ask-ast-mapper and ask-context-janitor left the library.
- Every skill whose `SKILL.md` or `skill.yaml` changed since 0.10.1 got a patch bump in `skill.yaml` (all 41). Reason: `ask update` offers a skill only when the installed version differs from the library version, so without the bumps users on a versioned 0.10.x install would get "All skills are up to date" and keep the old text. Installs from before the frontmatter fix have no `version` line and read as 0.0.0, so they update either way. Checked: a 0.10.1 install of two skills updated to one frontmatter block with `version: 1.0.1`, and a second `ask update` reported nothing to do.
- Note: six SKILL.md files still carry their own `version:` line, and two disagree with `skill.yaml` (skill-creator 2.0.0 vs 1.0.0, smart-booking-test 1.0.0 vs 2.1.x). `skill.yaml` is what the registry reads and the adapters strip the source frontmatter, so this has no effect on installs. Left as is.
- Written: `CHANGELOG.md` [0.10.2] (replaces [Unreleased], which only had the PR #5 and #6 items), `RELEASE_NOTES.md` v0.10.2, `TWEET.md`. Manifest recompiled, site regenerated.
- Not bumped yet: `agent-skill-kit.rb` and `Formula/agent-skill-kit.rb`. Their sha256 comes from the PyPI sdist, so they are bumped after publish (see `concepts/release-protocol.md`).
- Still open: `PUBLISHING.md` says to tag `vX.Y.Z`; existing tags have no `v`. `TAP_GITHUB_TOKEN` lacked write access at 0.10.1; unknown whether that was fixed.

## [2026-12-22] update | Dropped the validation gate from `ask-code-reviewer`

The tone check was a generic self-check. Its one real rule, that every critical issue needs a fix, moved into the report step.

## [2026-12-22] update | Prompt audit: conflicting and unmeasurable skill rules
- ask-adr-logger now runs only when the user asks for an ADR; ask-project-memory records decisions by default. Both used to trigger on "record decision" and save to different places.
- ask-laravel-mechanic: `migrate` needs the user's review and go-ahead, as in ask-db-migration-assistant.
- ask-system-architect-prime and ask-conceptual-integrity-sentinel: figures must come from a tool or report, not an estimate.
- ask-skill-creator: only `SKILL.md`, `skill.yaml`, `scripts/` and `tests/` are always created, because `ask validate` requires them. `config/` and `assets/` are optional.

## [2026-12-23] update | Homebrew release job no longer uses the `pypi` environment
`homebrew-update` in `release.yml` shared `environment: pypi` with `pypi-publish`. When it failed at 0.10.2 (tap push 403), GitHub marked the `pypi` deployment as failed although PyPI had 0.10.2. The job now has no environment; `TAP_GITHUB_TOKEN` is a repository secret (set with `gh secret set` without `--env`), so it is still available. `pypi-publish` is unchanged. See `concepts/release-protocol.md`.
