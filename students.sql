-- Create students table

CREATE TABLE students (
    student_id INT,
    name VARCHAR(50),
    department VARCHAR(30),
    year INT,
    marks INT
);

-- Insert student records

INSERT INTO students VALUES
(1, 'Isha', 'CSE', 3, 85),
(2, 'Rahul', 'BCA', 3, 72),
(3, 'Priya', 'CSE', 2, 91),
(4, 'Aman', 'IT', 3, 68),
(5, 'Neha', 'CSE', 3, 78),
(6, 'Riya', 'BCA', 2, 95);


-- 1. Display all student records

SELECT * FROM students;


-- 2. Display only name and department

SELECT name, department
FROM students;


-- 3. Find students with marks greater than 75

SELECT *
FROM students
WHERE marks > 75;


-- 4. Display students from CSE department

SELECT *
FROM students
WHERE department = 'CSE';


-- 5. Sort students by marks (descending)

SELECT *
FROM students
ORDER BY marks DESC;


-- 6. Display top 3 scorers

SELECT *
FROM students
ORDER BY marks DESC
LIMIT 3;