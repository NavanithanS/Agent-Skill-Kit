---
name: ask-python-refactor
description: Refactors working Python code for readability and maintainability in small, test-backed steps without changing behaviour, covering naming, smaller functions, code smells and Pythonic idioms. Use when asked to refactor, clean up or make Python code more Pythonic. Not for fixing bugs or other languages.
triggers: ["refactor python", "improve python code", "make pythonic", "remove code smells"]
---

<critical_constraints>
- Make sure tests cover the code before you refactor it.
- Name variables for what they hold (`user_count`, not `n`); loop indexes and conventional math names are fine.
- Extract a function when it does more than one job, not to reach a line count.
- Run the tests after every change.
- Keep each change small enough to commit or revert on its own; commit only when the user asks
</critical_constraints>

<naming>
Variables: descriptive nouns (user_count not n)
Functions: verb + object (calculate_total not calc)
Classes: entity nouns (OrderProcessor not OP)
</naming>

<code_smells>
- Duplicated code → extract to shared function
- Long parameter lists → group into dataclass
- Deep nesting → use early returns/guard clauses
- Magic numbers → replace with named constants
</code_smells>

<patterns>
## Dispatch Tables
```python
# Before: long if/elif chains
# After:
handlers = {'a': process_a, 'b': process_b}
handler = handlers.get(data.type, process_default)
return handler(data)
```

## Type Hints
```python
def get_user(user_id: int) -> Optional[User]:
    return db.find(user_id)
```
</patterns>

<workflow>
1. Ensure tests exist
2. Make small changes, verify each step
3. Run tests after every change
4. Keep changes small and separable
5. Review diff before finalizing
</workflow>
