# 4. Joins

A join matches rows from two tables on a column they share.

## Pattern

```sql
SELECT o.order_id, c.name
FROM orders o
INNER JOIN customers c ON c.customer_id = o.customer_id;
```

| Join | Keeps |
|---|---|
| INNER JOIN | Only rows that match in both tables |
| LEFT JOIN | Every left row, with NULLs where the right has no match |
| FULL JOIN | Every row from both sides |
| CROSS JOIN | Every left row paired with every right row |

- Put the alias on every column once two tables are involved. Both tables have customer_id, and SQL won’t guess.
- After a LEFT JOIN, a WHERE test on a right-table column drops the unmatched rows. Put that test in the ON clause to keep them.

## Tasks

- [4.1 Orders per customer, including zero](4.1_orders_per_customer_including_zero.sql)
- [4.2 Customers who never ordered](4.2_customers_who_never_ordered.sql)
- [4.3 Orders with names](4.3_orders_with_names.sql)
- [4.4 Employees and their managers](4.4_employees_and_their_managers.sql)
- [4.5 ON or WHERE](4.5_on_or_where.sql)
