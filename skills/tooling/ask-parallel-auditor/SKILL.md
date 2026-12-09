---
name: ask-parallel-auditor
description: Orchestrator skill that splits a target repository into chunks and runs multiple audit subagents in parallel to bypass context limits.
---

# ask-parallel-auditor

An orchestrator skill designed to bypass single-agent context limits by chunking repositories and spawning parallel subagents to conduct massive audits.

## Purpose

Use it for repository-wide scans that split into sizeable, independent chunks (for example, hundreds of files across unrelated modules).

`ask-parallel-auditor` implements the **Hierarchical Multi-Agent System (HMAS)** pattern. It acts as the Strategy Layer Orchestrator. It does not read the files itself. Instead, it chunks the repository and spawns multiple, isolated subagents (like `ask-owasp-security-review`).

<critical_constraints>
- Do not modify source code or logic; this is a read-only audit.
- Subagents multiply cost and time: each one re-reads context and reports back, and you then re-read its report. Delegate only when the target splits into genuinely independent, sizeable chunks. If you could finish the audit in a handful of tool calls, do it yourself.
- Group the target files into logical chunks, and keep spawn counts low: one subagent per sizeable independent chunk, never several on one small chunk.
- Brief each subagent fully the first time, launch independent ones in one message so they run concurrently, and do not redo their work once they report.
- Merge the results into one `PARALLEL_AUDIT_REPORT.md`.
</critical_constraints>

<workflow>
1. **Analyze target**: List the target files and directories.
2. **Chunking**: Group files into 5-10 file chunks to prevent subagent context blowout.
3. **Execution**: Generate shell commands to spawn specialized subagents (e.g., `ask-owasp-security-review`) on the distinct chunks.
4. **Aggregation**: Wait for output JSONs, concatenate, and synthesize the `PARALLEL_AUDIT_REPORT.md`.
</workflow>

## Usage

You invoke this skill when you need a comprehensive scan of a large project.

1. Tell the agent to "Run a parallel audit on the `src/` directory".
2. The orchestrator chunk the `src/` directory.
3. The orchestrator spawns background bash/python scripts to kick off identical subagents assigned to different chunks.
4. The orchestrator waits for the subagents to return their JSON/Markdown findings.
5. The orchestrator merges the results.

## Examples

### After (Parallel Orchestration)
The orchestrator splits the 80 files into 4 chunks, spawns 4 background workers, and merges their 4 JSON reports.

## Best Practices

- Make sure subagents being spawned are highly constrained (e.g., `disallowedTools: Write, Edit`) to prevent rogue autonomous destruction.
- Use `ask-context-janitor` on the aggregated results if the final report is still too massive.
