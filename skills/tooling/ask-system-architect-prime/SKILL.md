---
name: ask-system-architect-prime
description: Scores a repository's architecture (complexity, coverage, circular dependencies) and writes ARCHITECTURAL_AUDIT.md with a health grade and a Burn List. Use when asked for an architecture score, health grade or Burn List. For dead code and abstraction bloat, use ask-conceptual-integrity-sentinel; for a security audit, use ask-owasp-security-review.
triggers: ["architecture health score", "architectural audit report", "complexity score", "burn list"]
---

<critical_constraints>
- Read-only: do not modify code.
- If you find secrets, give only their location, never the value.
- Back each claim with a metric or a file reference.
- Write the result to ARCHITECTURAL_AUDIT.md, with a mermaid architecture diagram and a "Burn List" of the top 3 files to fix.
</critical_constraints>

<workflow>
1. **Reconnaissance**:
   - Scan structure.
   - Identify stack and patterns.
2. **Deep Analysis**:
   - Check complexity of top 10 files.
   - Run security scan.
   - Map code coverage.
3. **Synthesis**:
   - Generate `ARCHITECTURAL_AUDIT.md`.
</workflow>

<health_score>
Take complexity, coverage and circular-dependency figures from a tool or an existing report, and name the source. If a figure was not measured, write "not measured", leave it out of the grade, and say the grade is partial.
A+: CC<10 avg, 80%+ coverage, no circular deps, no secrets
A: CC<15 avg, 70%+ coverage
B: CC<20 avg, 50%+ coverage
C: CC>20 avg, <50% coverage
D-F: Critical security/architectural flaws
</health_score>

<complexity_ratings>
1-10: LOW → acceptable
11-20: MEDIUM → consider refactoring
21+: CRITICAL → immediate refactoring
</complexity_ratings>

<analysis_checklist>
Architecture: circular deps, leaky abstractions, tight coupling
Readability: self-documenting, naming (no data/temp/obj), consistency
Performance: N+1 queries, blocking I/O, redundant computations
Testing: unit vs integration, happy-path-only = "Fragile"
</analysis_checklist>

<output_template>
## Executive Summary
Score: [Grade] | Stack: [Tech] | Pattern: [Arch]

## Burn List 🔥
| Priority | File | Complexity | Issue | Fix |

## Architecture Diagram (mermaid)

## Detailed Findings
🏗️ Architecture | 📖 Readability | ⚡ Performance | 🧪 Testing
</output_template>
