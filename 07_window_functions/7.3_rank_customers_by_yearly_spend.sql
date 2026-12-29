-- 7.3 Rank customers by yearly spend
-- For each year, rank customers by their total spend, highest first. Return the year, customer
-- name, total spend and rank. Hint: YEAR(order_date) gets the year.
-- The ranking is right. Both fixes are inside the CTE: it is missing its SELECT, and there is a
-- comma missing between two columns.

-- your answer
WITH orders_yearly AS(
    YEAR(o.order_date) AS OrderYearNBR,
    c.customer_id AS CustomerID,
    c.name AS CustomerNM
    SUM(o.amount) AS YearlySpendAMT
    FROM orders o inner join customers c on c.customer_id = o.customer_id
    GROUP BY YEAR(o.order_date), c.customer_id, c.name
    )
SELECT 
    CustomerNM,
    OrderYearNBR,
    RANK() OVER (PARTITION BY OrderYearNBR ORDER BY YearlySpendAMT DESC) AS
SpendRankNBR,
    YearlySpendAMT
FROM orders_yearly
