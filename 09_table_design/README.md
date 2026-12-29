# 9. Table design

Choose the tables, data types and rules that keep bad data out.

## Pattern

```sql
CREATE TABLE departments (
    department_id INT NOT NULL PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    budget DECIMAL(12, 2) NOT NULL CHECK (budget >= 0)
);
```

- A primary key identifies one row. A foreign key must match a key in another table.
- Store each fact once. If changing one fact means editing many rows, it probably belongs in its own table.
- Use DECIMAL for money. FLOAT rounds.

## Tasks

- [9.1 Create the orders table](9.1_create_the_orders_table.sql)
- [9.2 Products on orders](9.2_products_on_orders.sql)
- [9.3 Fix the department column](9.3_fix_the_department_column.sql)
- [9.4 Create a view](9.4_create_a_view.sql)
