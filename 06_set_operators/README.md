# 6. Set operators

Joins add columns side by side. Set operators stack the rows of two queries.

## Pattern

```sql
SELECT customer_id FROM orders WHERE amount > 300
UNION
SELECT customer_id FROM orders WHERE order_date >= '2026-01-01';
```

| Operator | Returns |
|---|---|
| UNION ALL | All rows from both queries, duplicates kept |
| UNION | All rows from both queries, duplicates removed |
| INTERSECT | Rows found in both queries |
| EXCEPT | Rows in the first query but not the second |

- Both queries need the same number of columns, in the same order, with compatible types.
- Only one ORDER BY is allowed, at the very end.

## Tasks

- [6.1 One contact list](6.1_one_contact_list.sql)
- [6.2 Loyal customers](6.2_loyal_customers.sql)
- [6.3 Never ordered, a second way](6.3_never_ordered_a_second_way.sql)
