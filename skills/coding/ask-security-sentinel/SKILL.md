---
name: ask-security-sentinel
description: Pre-flight security checker. Scan for secrets and vulnerabilities.
triggers: ["scan for secrets", "sql injection check", "security check", "verify code safety"]
---

<critical_constraints>
- Run this check before a git commit or a deploy, so secrets and injection bugs are caught before they leave the machine.
- If you find a secret, stop and warn the user before going on, because a committed secret stays in git history even after it is deleted.
- Require parameterized queries, because SQL built from strings lets user input change the query.
</critical_constraints>

<secret_patterns>
- `sk_live_...` (Stripe)
- `ghp_...` (GitHub)
- `ey...` (JWT tokens)
→ If found: stop and warn the user. Move the secret to .env only if they ask.
</secret_patterns>

<vulnerability_checks>
## SQL Injection
❌ Bad: `DB::select("SELECT * FROM users WHERE id = $id")`
✅ Good: `DB::select("...", [$id])`

## XSS
- Check for `{!! $variable !!}` in Blade
- Ensure user explicitly confirmed safe HTML
</vulnerability_checks>
