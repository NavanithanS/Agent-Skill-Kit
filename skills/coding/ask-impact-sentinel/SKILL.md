---
name: ask-impact-sentinel
description: Guidelines for impact analysis, breaking change detection, strategic database design, and comprehensive database indexing review.
---

# Impact Sentinel

Use when you change shared functions or core logic, refactor code with many dependents, design or change database queries and schemas, or prepare a release.

<critical_constraints>
- Before you change a shared function, find its callers and confirm the change does not break them.
- If a breaking change is unavoidable, propose a migration path or a versioned API.
- When a change adds or changes a database query, run the indexing review in `references/indexing-review.md`. Cover the related models, services, repositories and tables, not only the modified file.
</critical_constraints>

<heuristics>
- If optimizing → compare before and after for performance and correctness.
- If accessing the database → check for missing indexes and N+1 queries.
- If finalizing a deployment → run the validations in Core Protocol step 3.
</heuristics>

## Core Protocol

1. **Impact analysis**: List the downstream effects of the change. Prefer additive changes (for example, a cache layer) over changing a shared function's return shape.
2. **Regression check**: Run the automated tests for the affected paths and report their output.
3. **Automated validation** before you clear code for production:
   - Syntax and lint: for example `php -l path/to/file.php` or `npm run lint`.
   - Root route status: request `/` through the framework and confirm HTTP 200, so global middleware did not break the stack. Laravel: `php artisan tinker --execute="echo app()->handle(Illuminate\Http\Request::create('/', 'GET'))->getStatusCode();"`
4. **Data access**: Avoid full table scans. Every new query path needs an index justification, and every dropped index must be confirmed unused.

## Indexing Review

`references/indexing-review.md` holds the procedure (query discovery, index audit, missing, inefficient and redundant indexes), the per-table output table and the migration format with rollback. Read it when a change touches a query.
