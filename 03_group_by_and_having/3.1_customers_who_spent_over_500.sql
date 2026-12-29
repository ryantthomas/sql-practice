-- 3.1 Customers who spent over 500
-- Return each customer’s total spend, only for customers who spent more than 500.

select
customer_id AS [Customer ID],
SUM(amount) AS [Total]
FROM orders
GROUP BY customer_id
HAVING SUM(amount) > 500
