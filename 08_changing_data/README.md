# 8. Changing data

Add, change and remove rows with INSERT, UPDATE and DELETE.

## Pattern

```sql
INSERT INTO customers (customer_id, name)
VALUES (6, 'Eli Stone');

UPDATE customers
SET name = 'Elias Stone'
WHERE customer_id = 6;

DELETE FROM customers
WHERE customer_id = 6;
```

- UPDATE or DELETE without a WHERE changes every row in the table.
- Run the WHERE as a SELECT first, to see which rows you are about to change.
- The checker shows the whole changed table after your statement runs. Each check starts from fresh tables.

## Tasks

- [8.1 Add an order](8.1_add_an_order.sql)
- [8.2 Give a raise](8.2_give_a_raise.sql)
- [8.3 Update using a join](8.3_update_using_a_join.sql)
- [8.4 Delete with a subquery](8.4_delete_with_a_subquery.sql)
