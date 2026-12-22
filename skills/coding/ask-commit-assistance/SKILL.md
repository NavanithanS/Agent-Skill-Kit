---
name: ask-commit-assistance
description: Code review, staging, and Conventional Commit message generation. Commits only when the user asks.
triggers: ["review my changes", "help commit", "draft commit message", "check for secrets"]
---

# Ask Commit Assistance

This skill assists in the "pre-commit" phase: scanning for secrets, reviewing new code, and staging files.

<critical_constraints>
- Run `git commit` only when the user asks for a commit in this conversation, and only after the branch check and the secrets scan pass. Otherwise stop at the drafted message and give the user the final `git commit` command.
- If the current branch is `release` or contains `release`, stop and ask the user whether to change branches before you do anything else.
- Stage specific files with `git add <file>`, not `git add .`.
- Warn about any scan finding before staging. Do not stage secrets or debug code without the user's confirmation, and clean up only when asked.
- You may edit `wiki/` and `AGENTS.md` during the documentation audit. Do not modify other source files.
- If the changes span unrelated domains, suggest separate atomic commits.
</critical_constraints>

<workflow>
1. **Branch check**: `git branch --show-current`.
2. **Review changes**: `git status`, `git diff`, `git diff --cached` and `git ls-files --others --exclude-standard`. Read the full contents of modified and untracked files.
3. **Documentation audit**: If the changes warrant it, update `AGENTS.md` or `wiki/`.
4. **Safety scan** of code and new docs for:
   - Secrets: API keys, tokens, passwords
   - Debug: print(), console.log(), dd()
   - Markers: TODO, FIXME, HACK
5. **Code review**: bugs, naming, refactoring opportunities, atomic splits.
6. **Stage** the reviewed and approved files, including your documentation updates.
7. **Ticket**: If the branch name, the plan or the conversation names an issue or ticket (e.g., `#123`), reference it in the message.
8. **Draft message**: two options, detailed and short (format below).
9. **Commit or hand over**: commit and report the hash if the user asked; otherwise give the `git commit -m "..."` command.
</workflow>

<commit_format>
Conventional Commits: `type(scope): description`. Types: feat, fix, docs, style, refactor, test, chore.

Option 1 (detailed): subject + body explaining why/what + optional footer (e.g., Fixes #123). Wrap the body at 72 characters.
Option 2 (short): subject line only.
</commit_format>
