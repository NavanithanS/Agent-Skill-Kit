---
name: ask-code-reviewer
description: >
  Start code reviews, PR checks, or bug analysis.
  Triggers: "review my code", "check this PR", "analyze for bugs", "code review".
  
  Do NOT use for:
  - Automating fixes (use `ask-python-refactor`).
  - Generating new features.
  
  Capabilities:
  - Static analysis: Correctness, Security, Performance, Style.
  - Feedback priority: Critical > Performance > Style.
---

# Code Review Protocol

## <critical_constraints>
1. Phrase suggestions as questions ("Why not use X?") rather than orders.
2. Explain why each suggested change improves the code.
3. Report every issue you find with its severity and confidence; order bugs and security issues before style.
4. Use `assets/report_template.md`.
</critical_constraints>

## <process>
1. **Context**: identify language, framework, purpose.
2. **Deep Scan**:
   - Check against `assets/checklist.md`.
   - **Correctness**: Logical flaws, null checks, race conditions.
   - **Security**: Injection, XSS, Secrets.
   - **Performance**: Big O, N+1 queries, leaks.
   - **Style**: Naming, idioms.
3. **Draft Report**:
   - Group by severity.
   - Include Location, Problem, Suggested Fix.
4. **<validation_gate>**:
   - Check tone. Ensure critical issues have fixes.
   - Run validation script.
   </validation_gate>
5. **Final Output**: Present Markdown report.
</process>

## <templates>
See `assets/report_template.md`.
</templates>
