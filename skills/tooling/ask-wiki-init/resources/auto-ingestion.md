# Deep Auto-Ingestion

Generate the pages one at a time, tracking progress in a plan file, so a large wiki does not depend on one long reply.

1. **Analyze the codebase**: Read `README.md` and the other `.md` files in the root. Read `composer.json`, `package.json`, `docker-compose.yml`, `.env.example` or similar manifests to identify the frameworks, dependencies and tech stack. Scan source directories (`app/`, `src/`, `resources/`) to map domain entities, services and integrations.
2. **Create the plan**: Create `wiki/INGESTION_PLAN.md` listing 7 to 15 deep pages, planned by category:
   - **Architecture** (2-4 pages): always `tech-stack.md`; others such as `request-flow.md`, `routing.md`.
   - **Modules** (2-5 pages): one per major feature area or domain module.
   - **Entities** (1-3 pages): key data models, their relationships and schemas.
   - **Integrations** (1-3 pages): external APIs, payment gateways, third-party services.
   Complex projects target 12-15 pages; simple ones 7-10.
3. **Write the pages**: Generate the pages in `INGESTION_PLAN.md` one at a time, without waiting for the user between pages. Check off each page when it is written, and continue until every page is checked off.
   - End every page with a `## See also` section of relative markdown links to related pages.
   - Give architecture pages an ASCII layered diagram where the system has distinct layers (frontend → bridge → backend → database).
4. **Write `overview.md`** with these sections:
   - `## What it is`: one-paragraph project description.
   - `## Who it's for`: target audiences (admins, end users, API consumers).
   - `## Core capabilities`: bullet list of major features.
   - `## Key numbers`: metrics counted from the codebase (for example "85 models", "73 controllers").
   - `## See also`: cross-links to related wiki pages.
5. **Link the wiki from the core files**: Update `README.md` and `AGENTS.md` (create them if missing) to point to the wiki. In `README.md`, add a section such as `## AI Knowledge Base` with `📖 [Explore the Wiki](wiki/index.md)`.
6. **Finalize**: Fill `index.md` with markdown tables (`| Page | Summary |`) grouped by category, then delete `wiki/INGESTION_PLAN.md`.
