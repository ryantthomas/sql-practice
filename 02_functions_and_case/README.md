# 2. Functions and CASE

Calculate new columns from existing ones, one row at a time.

## Pattern

```sql
SELECT
    UPPER(name) AS EmployeeNM,
    COALESCE(department, 'Unassigned') AS DepartmentNM,
    CASE
        WHEN salary >= 100000 THEN 'Six figures'
        ELSE 'Under six figures'
    END AS PayGroup
FROM employees;
```

- CASE stops at the first WHEN that is true, so put the strictest test first.
- `COALESCE(a, b)` returns the first value that is not NULL.
- Dividing a whole number by a whole number drops the decimals: `5 / 2` is 2, and `5 / 2.0` is 2.5.

## Tasks

- [2.1 Order size labels](2.1_order_size_labels.sql)
- [2.2 Date parts](2.2_date_parts.sql)
- [2.3 Replace a NULL](2.3_replace_a_null.sql)
- [2.4 First names](2.4_first_names.sql)
