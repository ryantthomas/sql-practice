-- 4.2 Customers who never ordered
-- List the names of customers who have never placed an order. Your last try from the chat is
-- below. The join is right, but the filter isn’t: what does a LEFT JOIN put in amount when there
-- is no order?

SELECT name
FROM customers c LEFT JOIN orders o on c.customer_id = o.customer_id 
WHERE amount = 0
