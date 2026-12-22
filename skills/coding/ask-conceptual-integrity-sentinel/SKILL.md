---
name: ask-conceptual-integrity-sentinel
description: Hunts dead code, bloated abstractions and architectural drift, and writes SENTINEL_REPORT.md. For an architecture health score, use ask-system-architect-prime; for a security audit, use ask-owasp-security-review.
triggers: ["find dead code", "abstraction bloat", "audit for complexity", "why is codebase fragile"]
---

<critical_constraints>
- Where code's purpose is unclear, flag it as "High Entropy" rather than guess.
- Where a call can't be traced, mark it "Untraceable - Refactor Required".
- Recommend removal or simplification, not more abstraction.
- State your assumptions.
- Write SENTINEL_REPORT.md with a "Burn List" of the top 3 too-clever files.
</critical_constraints>

<failure_modes>
- Assumption Drift: verify imports, don't assume from package.json
- Confusion Management: 500-line utils.js → flag, don't hallucinate
- Abstraction Bloat: 10-line logic in 3 class layers → "Premature Optimization"
</failure_modes>

<workflow>
1. Reconnaissance: find dead paths, run `scripts/bloat_scanner.js` (read its header for usage) for size-versus-structure outliers, and map the data flow
2. Interrogation: apply Simplicity Filter to every suggestion
3. Report: generate SENTINEL_REPORT.md
</workflow>

<simplicity_filter>
❌ Bad: "Refactor into Strategy Pattern" (adds weight)
✅ Good: "Delete Factory, use direct function call" (removes weight)
</simplicity_filter>

<output_format>
## SENTINEL_REPORT.md
- **Dead and redundant code**: the files and symbols found, with line counts; give a percentage only if a tool measured it
- **Critical Assumptions**: what I assumed (risks if wrong)
- **Burn List**: top 3 "too clever" files
- **Architecture Gaps**: missing tests, circular deps, no error boundaries
</output_format>

<heuristics>
- Low complexity/LOC ratio + large file → boilerplate/slop
- High complexity/LOC ratio + small file → code golf/unreadable
- Prop drilling >5 layers → architecture smell
</heuristics>
