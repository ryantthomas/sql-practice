# 7. Window functions

A window function calculates across a group of rows but keeps every row. GROUP BY would collapse them.

## Pattern

```sql
SELECT
    name,
    department,
    ROW_NUMBER() OVER (PARTITION BY department ORDER BY name) AS NameNBR
FROM employees;
```

- PARTITION BY is what the calculation restarts on. “For each year” means `PARTITION BY` the year.
- ORDER BY inside OVER sets the order used for ranking or accumulating.
- You can’t use a window function in WHERE. Put it in a CTE, then filter outside.

## Ranking on ties

For salaries 100, 100, 90, highest first:

| Function | Result | On a tie |
|---|---|---|
| ROW_NUMBER | 1, 2, 3 | Still unique |
| RANK | 1, 1, 3 | Ties, then skips |
| DENSE_RANK | 1, 1, 2 | Ties, no skip |

## Tasks

- [7.1 Second-highest salary](7.1_second_highest_salary.sql)
- [7.2 Running total per customer](7.2_running_total_per_customer.sql)
- [7.3 Rank customers by yearly spend](7.3_rank_customers_by_yearly_spend.sql)
- [7.4 Most recent order per customer](7.4_most_recent_order_per_customer.sql)
- [7.5 Compare to the department average](7.5_compare_to_the_department_average.sql)
- [7.6 Change since the last order](7.6_change_since_the_last_order.sql)
- [7.7 Share of the total](7.7_share_of_the_total.sql)
- [7.8 Same-day running total](7.8_same_day_running_total.sql)
