-- 7.2 Running total per customer
-- Show each order with a running total of amount for that customer, oldest first.

-- Level = 1 row per Order ID x Customer ID
SELECT o.order_id AS OrderID,
c.customer_id AS CustomerID,
c.name AS CustomerNM,
SUM(o.amount) OVER (PARTITION BY c.customer_id ORDER BY order_date) AS CustomerCumulativeAMT
FROM customers c INNER JOIN orders o on c.customer_id = o.customer_id 
