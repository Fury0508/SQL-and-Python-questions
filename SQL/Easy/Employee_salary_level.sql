-- Write an SQL query to find the average salaries of employees at each salary level. "Salary Level" are defined as per below conditions:
 
-- If the salary is less than 50000, label it as "Low".
-- If the salary is between 50000 and 100000 (inclusive), label it as "Medium".
-- If the salary is greater than 100000, label it as "High".
-- Round the average to nearest integer. Display the output in ascending order of salary level.

with cte as (SELECT *,
CASE WHEN salary < 50000 then "Low"
WHEN salary between 50000 and 100000 Then "Medium"
WHEN salary > 100000 THEN "High"
end as Salary_Level
FROM Employees)

SELECT Salary_Level, AVG(salary) as avg_salary from cte group by salary_level order by salary_level