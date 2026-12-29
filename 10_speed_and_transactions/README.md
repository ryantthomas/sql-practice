# 10. Speed and transactions

Make queries fast with indexes, and make changes safe with transactions.

## Pattern

```sql
CREATE INDEX ix_employees_department
ON employees (department)
INCLUDE (name, salary);

BEGIN TRANSACTION;
    UPDATE employees SET manager_id = 3 WHERE employee_id = 8;
    -- check the result, then keep it or undo it
COMMIT;   -- or ROLLBACK;
```

- An index helps SQL jump to the rows it needs, but every index makes INSERT, UPDATE and DELETE a little slower.
- A function around a column in WHERE usually stops SQL from jumping straight to those rows in an index.
- Everything inside a transaction is saved together or undone together.

## Tasks

- [10.1 Pick an index](10.1_pick_an_index.sql)
- [10.2 Make the filter index-friendly](10.2_make_the_filter_index_friendly.sql)
- [10.3 Move an order safely](10.3_move_an_order_safely.sql)
- [10.4 Two people at once](10.4_two_people_at_once.sql)
