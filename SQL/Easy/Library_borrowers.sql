-- Imagine you're working for a library and you're tasked with generating 
-- a report on the borrowing habits of patrons. You have two tables 
-- in your database: Books and Borrowers.
 
-- Write an SQL to display the name of each borrower along 
-- with a comma-separated list of the books they have borrowed 
-- in alphabetical order, display the output in ascending order of Borrower Name.


SELECT BorrowerName, STRING_AGG(BookName,',') within group(order by bookname asc) as book_name
FROM borrowers b inner join books bo
on b.BookID = bo.BookID
group by BorrowerName