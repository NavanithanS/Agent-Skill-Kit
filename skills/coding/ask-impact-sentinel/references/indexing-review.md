# Database Indexing Review

Run this review when a change adds or changes a database query. Cover the related models, services, repositories and tables that the query touches, not only the modified file.

## Scope of Analysis

The review covers:
- The modified controller or module itself.
- All Eloquent/ORM models referenced directly or indirectly.
- Service classes and repository layers that execute queries on behalf of the controller.
- Database tables involved in joins, subqueries, and relationship eager-loads.
- Scheduled jobs, observers, or event listeners that query the same tables.

## Step-by-Step Procedure

1. **Query Discovery**
   - Trace every database query executed by the feature (including relationships, scopes, and raw queries).
   - List each query with its origin (model, service, repository, or raw statement).
   - Flag N+1 patterns, full-table scans, and unoptimized joins.

2. **Existing Index Audit**
   - Retrieve the current index definitions for every involved table.
   - For SQL databases, run or simulate `SHOW INDEX FROM <table>` (MySQL) or `\d <table>` (PostgreSQL).
   - For MongoDB, inspect `db.collection.getIndexes()`.
   - Map each existing index to the queries it serves.

3. **Missing Index Identification**
   - For each discovered query, determine the optimal index strategy.
   - Identify `WHERE`, `ORDER BY`, `GROUP BY`, and `JOIN ON` columns that lack supporting indexes.
   - Recommend **compound indexes** where multiple columns are filtered or sorted together.
   - For MongoDB, consider field order in compound indexes to match query patterns.

4. **Inefficient Index Detection**
   - Identify indexes with poor selectivity (e.g., boolean columns indexed alone).
   - Detect over-broad indexes that could be narrowed with a prefix or partial index.
   - Flag indexes whose column order does not match the most common query patterns.

5. **Redundant / Unused Index Detection**
   - Identify indexes that are strict prefixes of other compound indexes (and therefore redundant).
   - Detect indexes on columns never referenced in any query path.
   - Flag duplicate indexes (same columns, same order).

6. **Recommendation & Justification**
   - For each recommendation, explain:
     - **What**: The exact index to add, modify, or drop.
     - **Why**: The query it serves and the performance problem it solves.
     - **Impact**: Expected improvement (e.g., "converts a full collection scan to an index seek on ~50k documents").
     - **Trade-off**: Write-performance cost or storage overhead, if relevant.

7. **Migration Script Generation**
   - Provide ready-to-use migration or index creation scripts.
   - For Laravel: generate a complete migration file using `Schema::table` with `$table->index()` or `$table->unique()`.
   - For MongoDB: provide `db.collection.createIndex()` commands or an equivalent migration.
   - For raw SQL: provide `CREATE INDEX` / `DROP INDEX` statements.
   - Include a rollback / `down()` method for every migration.

## Indexing Review Output Format

Present the indexing review in a structured table per table/collection:

```markdown
## Indexing Review: `<table_name>`

| # | Type        | Columns / Fields           | Rationale                              | Impact                                  |
|---|-------------|----------------------------|----------------------------------------|-----------------------------------------|
| 1 | ADD INDEX   | `status, created_at`       | Filters on status + date sort          | Eliminates full scan on 100k+ rows      |
| 2 | ADD COMPOUND| `tenant_id, category, name`| Multi-tenant filtered listing          | Index seek instead of collscan          |
| 3 | DROP INDEX  | `idx_old_status`           | Redundant — prefix of index #1         | Saves ~2MB storage, reduces write cost  |
| 4 | MODIFY      | `idx_name` → add `deleted_at` | Soft-delete queries not covered    | Avoids fetching trashed records         |
```

Followed by the migration script:

```php
// Example Laravel migration
public function up(): void
{
    Schema::table('components', function (Blueprint $table) {
        $table->index(['status', 'created_at'], 'idx_components_status_created');
        $table->index(['tenant_id', 'category', 'name'], 'idx_components_tenant_cat_name');
        $table->dropIndex('idx_old_status');
    });
}

public function down(): void
{
    Schema::table('components', function (Blueprint $table) {
        $table->dropIndex('idx_components_status_created');
        $table->dropIndex('idx_components_tenant_cat_name');
        $table->index(['status'], 'idx_old_status');
    });
}
```
