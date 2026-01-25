-- You are provided with two tables: Students and Grades. 
-- Write a SQL query to find students who have higher 
-- grade in Math than the average grades of all the students together in Math. Display student name and grade in Math order by grades.


with cte as(
SELECT avg(grade) as avg_grade FROM grades g
where subject = 'Math')

SELECT student_name, grade  FROM students s
INNER JOIN grades g
on s.student_id = g.student_id
where subject = 'Math' and grade >(SELECT avg_grade FROM cte )
order by grade