-- 7.4 Most recent order per customer
-- Return each customer’s most recent order. This is your answer from the chat, and the CTE and
-- filter are right.
-- Two things to fix: customer_id in PARTITION BY needs a table alias, because both tables have
-- that column. Then sort by order_date, since IDs don’t always follow dates.

WITH sorted_orders AS (SELECT ROW_NUMBER() 
OVER (PARTITION BY customer_id ORDER BY order_id desc) AS SortNBR,
o.order_id AS OrderID,
c.customer_id AS CustomerID,
c.name AS CustomerNM
FROM orders o left join customers c on c.customer_id = o.customer_id)

SELECT CustomerID, CustomerNM, OrderID
FROM sorted_orders
WHERE SortNBR = 1
