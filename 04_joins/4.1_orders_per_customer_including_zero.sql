-- 4.1 Orders per customer, including zero
-- Show each customer’s name and number of orders, including customers with zero.

SELECT c.name AS CustomerNM,
COUNT(o.order_id) AS OrderQTY
FROM customers c LEFT JOIN orders o on c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name
