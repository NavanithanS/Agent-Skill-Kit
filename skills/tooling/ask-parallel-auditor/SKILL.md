---
name: ask-parallel-auditor
description: Splits a very large repository into independent chunks and runs read-only audit subagents on them in parallel. Use only when asked for a parallel or chunked audit; for a single-pass audit, use ask-system-architect-prime or ask-conceptual-integrity-sentinel.
---

# ask-parallel-auditor

An orchestrator skill that chunks a large repository and runs audit subagents on the chunks in parallel.

## Purpose

Use it for repository-wide scans that split into sizeable, independent chunks (for example, hundreds of files across unrelated modules).

<critical_constraints>
- Do not modify source code or logic; this is a read-only audit.
- Subagents multiply cost and time: each one re-reads context and reports back, and you then re-read its report. Delegate only when the target splits into genuinely independent, sizeable chunks. If you could finish the audit in a handful of tool calls, do it yourself.
- Group the target files into logical chunks, and keep spawn counts low: one subagent per sizeable independent chunk, never several on one small chunk.
- Brief each subagent fully the first time, launch independent ones in one message so they run concurrently, and do not redo their work once they report.
- Merge the results into one `PARALLEL_AUDIT_REPORT.md`.
</critical_constraints>

<workflow>
1. **Analyze target**: List the target files and directories.
2. **Chunking**: Group files into chunks by module, each big enough to repay a subagent's start-up reading.
3. **Execution**: Start one read-only subagent per chunk (for example, briefed with `ask-owasp-security-review`), all in one message.
4. **Aggregation**: Merge their reports into `PARALLEL_AUDIT_REPORT.md`.
</workflow>

## Best Practices

- Make sure subagents being spawned are highly constrained (e.g., `disallowedTools: Write, Edit`) to prevent rogue autonomous destruction.
