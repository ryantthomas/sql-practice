# 5. Subqueries and CTEs

Use the result of one query inside another.

## Pattern

```sql
WITH daily_orders AS (
    SELECT order_date, SUM(amount) AS DailyAMT
    FROM orders
    GROUP BY order_date
)
SELECT order_date, DailyAMT
FROM daily_orders
WHERE DailyAMT > 300;
```

- A CTE is a full query, so it needs its own SELECT.
- The outer query sees only the columns the CTE selected, under the names the CTE gave them.
- A correlated subquery mentions a column from the outer query, so it acts as if it runs once per outer row.
- `NOT IN` returns nothing if its list contains a NULL. `NOT EXISTS` doesn’t have that problem.

## Tasks

- [5.1 Above the company average](5.1_above_the_company_average.sql)
- [5.2 Above the department average](5.2_above_the_department_average.sql)
- [5.3 EXISTS](5.3_exists.sql)
- [5.4 Average of a total](5.4_average_of_a_total.sql)
- [5.5 Walk the org chart](5.5_walk_the_org_chart.sql)
