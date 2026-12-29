-- The three practice tables. Every check starts from a fresh copy, so nothing you run can break them.
CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    name VARCHAR(50)              -- two different customers share a name, so use customer_id to tell them apart
);
INSERT INTO customers VALUES
    (1, 'Ava Reed'), (2, 'Ben Cole'), (3, 'Cara Diaz'), (4, 'Dev Shah'), (5, 'Ava Reed');

CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_id INT,              -- matches customers.customer_id
    order_date DATE,
    amount DECIMAL(10, 2)
);
INSERT INTO orders VALUES
    (101, 1, '2025-03-02', 250.00),
    (102, 2, '2025-03-02', 400.00),
    (103, 1, '2025-07-19', 300.00),
    (104, 3, '2026-01-08', 120.00),
    (105, 2, '2026-02-14', 400.00),
    (106, 1, '2026-02-14', 90.00),
    (107, 1, '2026-02-14', 60.00),
    (108, 5, '2026-05-30', 700.00);

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    name VARCHAR(50),
    manager_id INT,               -- matches employees.employee_id, NULL for the person at the top
    department VARCHAR(50),
    salary INT
);
INSERT INTO employees VALUES
    (1, 'Maya Lin', NULL, 'Executive', 200000),
    (2, 'Omar Fox', 1, 'Sales', 120000),
    (3, 'Priya Nair', 1, 'Engineering', 150000),
    (4, 'Leo Park', 2, 'Sales', 80000),
    (5, 'Nina West', 2, 'Sales', 80000),
    (6, 'Sam Ortiz', 3, 'Engineering', 130000),
    (7, 'Tess Hall', 3, 'Engineering', 130000),
    (8, 'Raj Bose', 6, 'Engineering', 155000);
