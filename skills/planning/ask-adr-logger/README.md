---
title: ADR Logger
name: ask-adr-logger
description: Writes an Architectural Decision Record (ADR) when the user asks for one. For recording decisions in general, use ask-project-memory.
---

# ADR Logger

Writes an Architectural Decision Record (ADR) when the user asks for one. For recording decisions in general, use ask-project-memory.

## Purpose

To capture the context, decision, and consequences of architectural changes in a consistent format (ADR). This helps document the "why" behind technical choices for future reference.

## When to Use

Only when the user asks for an ADR. Decisions that suit one:

- A tech stack change (e.g., "Switch to Tailwind").
- Adopting a significant design pattern.
- Adding or removing a major dependency.
- A structural change to the codebase.

## Usage

Use the provided script to generate a new ADR file.

```bash
python skills/planning/ask-adr-logger/scripts/create_adr.py --title "Use Tailwind CSS"
```

The script will:
1.  Find the next available ADR number (e.g., `001`, `002`).
2.  Create a file in `docs/ADR/` (e.g., `docs/ADR/001-use-tailwind-css.md`).
3.  Populate it with the standard ADR template.

## Template Content

The generated file will include:

-   **Title**: The decision name.
-   **Context**: What was the problem? What were the options?
-   **Decision**: What did we choose?
-   **Consequences**: What are the trade-offs (good and bad)?
