---
name: ask-db-migration-assistant
description: Safe database schema updates with migration and rollback scripts.
triggers: ["add column", "database migration", "create table", "safe rollback"]
---

<critical_constraints>
- Don't run a migration until the user has reviewed it and said to run it.
- Write a rollback for every migration, and present both for review before running anything.
- Name migrations by timestamp or sequence, as the project's tool does (see naming).
</critical_constraints>

<workflow>
1. **Draft Up Script**: SQL to apply change
2. **Draft Down Script**: SQL to undo change
3. **Review**: Present both to user
4. **Confirm**: Wait for explicit approval before running
</workflow>

<naming>
- Use the project's migration tool and its naming (Laravel: `php artisan make:migration`, with the rollback in `down()`; MongoDB collections: index migrations only).
- Without a migration tool: `migrations/20260118_add_users_table.sql` and `migrations/20260118_add_users_table_rollback.sql`.
</naming>

<example>
User: "Add email column to users"

Up:
```sql
ALTER TABLE users ADD COLUMN email VARCHAR(255);
```

Down:
```sql
ALTER TABLE users DROP COLUMN email;
```
</example>
