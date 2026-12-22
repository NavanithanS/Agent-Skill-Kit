---
title: "Skill library — 41 agent skills for Claude Code, Codex, Gemini CLI and Cursor"
description: "Browse all 41 Agent Skill Kit skills across coding, planning, tooling. Each installs to Claude Code, Codex, Gemini CLI, Cursor or Antigravity with one command."
---

# Skill library

All 41 skills in [Agent Skill Kit](https://navanithans.github.io/Agent-Skill-Kit/), across 3 categories. Every skill installs to any of 5 agents with a single command:

```bash
ask copy claude --skill <skill-name>
```

Prefer a UI? Use the [interactive command builder](https://navanithans.github.io/Agent-Skill-Kit/docs/).

## Coding (27)

### [ask-bug-finder](coding/ask-bug-finder/)

Debugs errors, failing tests, crashes and unexpected behaviour by reproducing each failure, isolating its cause and testing one hypothesis per change, then fixes root causes and adds regression tests. Not for reviewing working code.

```bash
ask copy claude --skill ask-bug-finder
```

### [ask-code-reviewer](coding/ask-code-reviewer/)

Reviews code changes, PRs or suspected bugs for correctness, security, performance and style, with fixes ranked by severity. Use for: review my code, check this PR, analyze for bugs, code review. Not for applying fixes or building features.

```bash
ask copy claude --skill ask-code-reviewer
```

### [ask-commit-assistance](coding/ask-commit-assistance/)

Assist with code review and staging. Commits only when the user asks.

```bash
ask copy claude --skill ask-commit-assistance
```

### [ask-component-scaffolder](coding/ask-component-scaffolder/)

Standardizes UI component creation by generating a consistent folder structure and files.

```bash
ask copy claude --skill ask-component-scaffolder
```

### [ask-conceptual-integrity-sentinel](coding/ask-conceptual-integrity-sentinel/)

Hunts dead code, bloated abstractions and architectural drift, and writes SENTINEL_REPORT.md. For an architecture health score, use ask-system-architect-prime; for a security audit, use ask-owasp-security-review.

```bash
ask copy claude --skill ask-conceptual-integrity-sentinel
```

### [ask-db-migration-assistant](coding/ask-db-migration-assistant/)

Ensures safe database schema updates by requiring migration and rollback scripts before execution.

```bash
ask copy claude --skill ask-db-migration-assistant
```

### [ask-docker-expert](coding/ask-docker-expert/)

Expert guidance on Docker, Docker Compose, and container optimization. Focuses on multi-stage builds and security.

```bash
ask copy claude --skill ask-docker-expert
```

### [ask-effective-llm-coder](coding/ask-effective-llm-coder/)

Guides the agent in effective LLM-assisted coding using best practices for declarative workflows, simplicity, tenacity, and iterative refinement.

```bash
ask copy claude --skill ask-effective-llm-coder
```

### [ask-explaining-code](coding/ask-explaining-code/)

Explains code, diffs and agent changes step by step with analogies: STE prose, diagrams of how modules connect, or a self-contained HTML explainer.

```bash
ask copy claude --skill ask-explaining-code
```

### [ask-fastapi-architect](coding/ask-fastapi-architect/)

Expert scaffolding for FastAPI projects. Enforces Pydantic V2, Async Database patterns, and Dependency Injection.

```bash
ask copy claude --skill ask-fastapi-architect
```

### [ask-flutter-architect](coding/ask-flutter-architect/)

Senior Flutter skill using FVM. Enforces project-specific standards: Provider, Layer-First Architecture, Stream-based Services, and strict coding conventions.

```bash
ask copy claude --skill ask-flutter-architect
```

### [ask-flutter-mechanic](coding/ask-flutter-mechanic/)

Maintenance skill for Flutter projects using FVM. Handles clean builds, iOS/Android specific fixes, asset generation, and release protocols.

```bash
ask copy claude --skill ask-flutter-mechanic
```

### [ask-impact-sentinel](coding/ask-impact-sentinel/)

Impact analysis, breaking-change detection and database indexing review for changes to shared functions or core logic, code with many dependents, database queries or schemas, and releases.

```bash
ask copy claude --skill ask-impact-sentinel
```

### [ask-laravel-architect](coding/ask-laravel-architect/)

Laravel scaffolding for SQL or MongoDB (official or Jenssegers driver), SoftDeletes, and API standards. Use when scaffolding Laravel controllers, models or migrations, or asking about Eloquent practices.

```bash
ask copy claude --skill ask-laravel-architect
```

### [ask-laravel-mechanic](coding/ask-laravel-mechanic/)

Senior maintenance skill. Enforces "Zero Data Loss" policies and handles Mongo/SQL debugging.

```bash
ask copy claude --skill ask-laravel-mechanic
```

### [ask-nextjs-architect](coding/ask-nextjs-architect/)

Expert scaffolding for Next.js 14+ (App Router). Enforces Server Components, Server Actions, and SEO best practices.

```bash
ask copy claude --skill ask-nextjs-architect
```

### [ask-owasp-security-review](coding/ask-owasp-security-review/)

Conduct a thorough static security review of code, identifying vulnerabilities aligned with OWASP Top 10 risks, with severity ratings and remediation suggestions.

```bash
ask copy claude --skill ask-owasp-security-review
```

### [ask-python-refactor](coding/ask-python-refactor/)

Refactors working Python code for readability and maintainability in small, test-backed steps without changing behaviour, covering naming, smaller functions, code smells and Pythonic idioms. Use when asked to refactor, clean up or make Python code more Pythonic. Not for fixing bugs or other languages.

```bash
ask copy claude --skill ask-python-refactor
```

### [ask-readme-gardener](coding/ask-readme-gardener/)

Keeps documentation in sync with code by updating the README.md when features or APIs are added.

```bash
ask copy claude --skill ask-readme-gardener
```

### [ask-refactoring-readability](coding/ask-refactoring-readability/)

Refactor code to enhance readability, following principles like DRY, meaningful names, and modularization.

```bash
ask copy claude --skill ask-refactoring-readability
```

### [ask-security-sentinel](coding/ask-security-sentinel/)

Pre-flight security checker. Scans for exposed secrets and vulnerable patterns properly.

```bash
ask copy claude --skill ask-security-sentinel
```

### [ask-shadcn-architect](coding/ask-shadcn-architect/)

Strictly enforces shadcn/ui patterns, imports, and CLI usage when creating or modifying React UI components.

```bash
ask copy claude --skill ask-shadcn-architect
```

### [ask-shadcn-mechanic](coding/ask-shadcn-mechanic/)

Maintenance for shadcn/ui components: customization, responsive layout debugging and Form/Zod wiring, keeping the design system intact.

```bash
ask copy claude --skill ask-shadcn-mechanic
```

### [ask-ste-writing](coding/ask-ste-writing/)

Rewrites wordy docs, runbooks, PR descriptions and summaries in ~80% ASD-STE100, a controlled language: short sentences, active voice, plain words.

```bash
ask copy claude --skill ask-ste-writing
```

### [ask-unit-test-generation](coding/ask-unit-test-generation/)

Automates creation of comprehensive unit tests for functions or classes, emphasizing coverage of edge cases and assertions.

```bash
ask copy claude --skill ask-unit-test-generation
```

### [ask-vue-architect](coding/ask-vue-architect/)

Expert scaffolding for Vue 3. Specialized for Laravel Inertia stacks, but supports Nuxt/Vite. Enforces Composition API & TypeScript.

```bash
ask copy claude --skill ask-vue-architect
```

### [ask-vue-mechanic](coding/ask-vue-mechanic/)

Expert maintenance skill for Vue 3 within Laravel Inertia. Fixes navigation reloads, prop mismatches, and reactivity issues.

```bash
ask copy claude --skill ask-vue-mechanic
```

## Planning (6)

### [ask-adr-logger](planning/ask-adr-logger/)

Writes an Architectural Decision Record (ADR) when the user asks for one. For recording decisions in general, use ask-project-memory.

```bash
ask copy claude --skill ask-adr-logger
```

### [ask-brainstorm](planning/ask-brainstorm/)

Explores user intent, requirements, and design before implementation, when the user asks to brainstorm or the requirements are unclear.

```bash
ask copy claude --skill ask-brainstorm
```

### [ask-buildmaster](planning/ask-buildmaster/)

Smart Epic Orchestration Agent - Acts as PM + Tech Lead + Delivery Manager for epic planning, execution, and delivery.

```bash
ask copy claude --skill ask-buildmaster
```

### [ask-hold-code](planning/ask-hold-code/)

Planning-mode lock that prevents code generation until the user explicitly approves implementation.

```bash
ask copy claude --skill ask-hold-code
```

### [ask-project-memory](planning/ask-project-memory/)

Maintains a 'Project Brain' by recording architectural decisions and tech stack choices in a memory file.

```bash
ask copy claude --skill ask-project-memory
```

### [ask-solution-architect](planning/ask-solution-architect/)

Runs structured ideation and architecture sessions (SCAMPER, Six Thinking Hats, Design Thinking) and compares options in tables. Not for code generation.

```bash
ask copy claude --skill ask-solution-architect
```

## Tooling (8)

### [ask-add-agent](tooling/ask-add-agent/)

How to add support for new AI code editors to Agent Skill Kit

```bash
ask copy claude --skill ask-add-agent
```

### [ask-parallel-auditor](tooling/ask-parallel-auditor/)

Splits a very large repository into independent chunks and runs read-only audit subagents on them in parallel. Use only when asked for a parallel or chunked audit; for a single-pass audit, use ask-system-architect-prime or ask-conceptual-integrity-sentinel.

```bash
ask copy claude --skill ask-parallel-auditor
```

### [ask-pdf-processing](tooling/ask-pdf-processing/)

Extracts text and tables from PDFs, fills PDF forms and merges PDFs with pypdf and pdfplumber. Use when a task reads, fills or combines PDF documents. Not for creating new PDFs or OCR on scanned pages.

```bash
ask copy claude --skill ask-pdf-processing
```

### [ask-skill-capture](tooling/ask-skill-capture/)

Meta-skill. Analyzes the current session's lessons and saves them as a permanent reusable skill.

```bash
ask copy claude --skill ask-skill-capture
```

### [ask-skill-creator](tooling/ask-skill-creator/)

Teaches AI agents how to create skills for Agent Skill Kit

```bash
ask copy claude --skill ask-skill-creator
```

### [ask-smart-booking-test](tooling/ask-smart-booking-test/)

An advanced autonomous testing skill for verifying end-to-end booking flows. Specializes in Flights, Movies, and Tours with integrated Payment Gateway testing.

```bash
ask copy claude --skill ask-smart-booking-test
```

### [ask-system-architect-prime](tooling/ask-system-architect-prime/)

Scores a repository's architecture (complexity, coverage, circular dependencies) and writes ARCHITECTURAL_AUDIT.md with a health grade and a Burn List. Use when asked for an architecture score, health grade or Burn List. For dead code and abstraction bloat, use ask-conceptual-integrity-sentinel; for a security audit, use ask-owasp-security-review.

```bash
ask copy claude --skill ask-system-architect-prime
```

### [ask-wiki-init](tooling/ask-wiki-init/)

Scaffolds the LLM Wiki pattern into any project — a persistent, compounding knowledge base maintained by AI agents.

```bash
ask copy claude --skill ask-wiki-init
```

---

[Documentation](https://navanithans.github.io/Agent-Skill-Kit/) · [Command builder](https://navanithans.github.io/Agent-Skill-Kit/docs/) · [GitHub](https://github.com/NavanithanS/Agent-Skill-Kit) · [PyPI](https://pypi.org/project/agent-skill-kit/)
