---
name: ask-bug-finder
description: Debugs errors, failing tests, crashes and unexpected behaviour by reproducing each failure, isolating its cause and testing one hypothesis per change, then fixes root causes and adds regression tests. Not for reviewing working code.
triggers: ["help find this bug", "debug this error", "why is this failing", "systematic debugging"]
---

<critical_constraints>
- Reproduce the bug before you fix it.
- Read the full error message and stack trace.
- Form a hypothesis before you change code, and change one thing at a time.
- Fix the root cause, not the symptom.
- Add a test that fails without the fix.
</critical_constraints>

<process>
1. **Reproduce**:
   - Ensure consistent steps.
   - Compare expected vs actual.
   - Check all environments.
2. **Gather**:
   - Collect error messages and logs.
   - Review recent changes.
   - Check environment details.
3. **Hypothesize**:
   - Identify suspect components.
   - Seek simplest explanation.
4. **Test**:
   - Add strategic logging.
   - detailed assertions.
   - Comment out sections.
5. **Fix**:
   - Make minimal changes.
   - Verify fix.
   - Check regressions.
   - Add test case.
</process>

<when_stuck>
- Check the obvious first: is the server or service running, and are you on the right branch and environment?
- Build a minimal reproduction.
- Search the codebase and issue tracker for similar errors.
</when_stuck>
