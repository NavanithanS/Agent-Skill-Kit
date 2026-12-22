---
name: ask-laravel-mechanic
description: Laravel maintenance with Zero Data Loss policy, Mongo/SQL debugging.
triggers: ["fix n+1 query", "debug laravel queue", "check log files", "restore soft deleted"]
---

<critical_constraints>
- Never run `migrate:fresh` on production or staging, or `migrate:reset` on production; they destroy the database.
- Never run `db:seed` on production; it overwrites data.
- Never run `Model::truncate()` on production without a backup.
- Run `php artisan env` before any dangerous command, to confirm the environment.
- Use `migrate --pretend` when unsure what a migration will do.
- Restart the queue after a code deployment, so workers load the new code.
</critical_constraints>

<safety_commands>
⚠️ Ask first: `migrate` (forward only), after the user has reviewed the migration and said to run it
✅ Safe test: `migrate --pretend` (shows SQL without running)
✅ Cache clear: `optimize:clear`
✅ Queue restart: `queue:restart` (after deploy!)
</safety_commands>

<soft_delete_restore>
```php
User::withTrashed()->find($id)->restore();
```
</soft_delete_restore>

<debugging>
## Database Inspection
- SQL: `php artisan model:show User`
- Mongo: `php artisan tinker --execute="dump(App\Models\User::first()->getAttributes())"`

## N+1 Prevention
```php
// In AppServiceProvider::boot()
Model::preventLazyLoading(!app()->isProduction());
```

## Common Errors
- "member function on null" → Mongo relation with SQL syntax, check `with()`
- "MongoDB\... not found" → wrong namespace, check composer.json
</debugging>

<log_analysis>
```bash
# Single channel
tail -n 50 storage/logs/laravel.log

# Daily channel
tail -n 50 storage/logs/laravel-$(date +%Y-%m-%d).log

# Search with context
grep -C 5 "User ID 505" storage/logs/laravel.log
```

Keywords: local.ERROR, QueryException, ModelNotFound, MassAssignmentException
</log_analysis>

<queue_forensics>
- Status: `queue:monitor default`
- Failed: `queue:failed`
- Retry one: `queue:retry <UUID>`
- Flush all: `queue:flush` (careful!)
</queue_forensics>
