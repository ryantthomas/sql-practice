# 3. GROUP BY and HAVING

GROUP BY collapses many rows into one row per group.

## Pattern

```sql
SELECT manager_id, COUNT(*) AS ReportQTY
FROM employees
WHERE manager_id IS NOT NULL   -- filters rows, before grouping
GROUP BY manager_id
HAVING COUNT(*) >= 2           -- filters groups, after grouping
ORDER BY ReportQTY DESC;
```

- Every selected column that isn’t inside SUM, COUNT, AVG, MIN or MAX must be in the GROUP BY.
- `COUNT(*)` counts rows. `COUNT(column)` skips rows where that column is NULL.
- Before you write, say the level out loud: “1 row per manager”. That is your GROUP BY.

## Tasks

- [3.1 Customers who spent over 500](3.1_customers_who_spent_over_500.sql)
- [3.2 Department summary](3.2_department_summary.sql)
- [3.3 Orders by year](3.3_orders_by_year.sql)
- [3.4 WHERE and HAVING together](3.4_where_and_having_together.sql)
- [3.5 Two kinds of count](3.5_two_kinds_of_count.sql)
- [3.6 Repeat days](3.6_repeat_days.sql)
