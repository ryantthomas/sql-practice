-- 7.1 Second-highest salary
-- Find everyone who earns the second-highest salary in each department. Return department, name
-- and salary.

WITH salaries_sorted AS (SELECT 
    DENSE_RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS SalaryRankNBR,
    employee_id AS EmployeeID,
    name AS EmployeeNM,
    salary AS SalaryAMT,
    department AS DepartmentNM
FROM employees)

SELECT EmployeeNM,
DepartmentNM,
SalaryAMT
FROM salaries_sorted
WHERE SalaryRankNBR = 2
