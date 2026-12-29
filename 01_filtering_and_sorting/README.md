# 1. Filtering and sorting

Pick the columns you want, keep only the rows you want, and put them in order.

## Pattern

```sql
SELECT TOP (3) name, salary
FROM employees
WHERE department IN ('Sales', 'Engineering')
  AND salary BETWEEN 50000 AND 90000
ORDER BY salary DESC, name;
```

- You write SELECT first, but SQL runs it late: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY.
- A column alias works in ORDER BY but not in WHERE, because WHERE runs before SELECT.
- NULL means unknown, so test it with `IS NULL` or `IS NOT NULL`, never `=` or `!=`.

## Tasks

- [1.1 Sales team by pay](1.1_sales_team_by_pay.sql)
- [1.2 The top of the org chart](1.2_the_top_of_the_org_chart.sql)
- [1.3 Orders in a date range](1.3_orders_in_a_date_range.sql)
- [1.4 Name search](1.4_name_search.sql)
- [1.5 Two biggest orders](1.5_two_biggest_orders.sql)
