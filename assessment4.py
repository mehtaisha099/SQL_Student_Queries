import mysql.connector

# Connect to database
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="company_db"
)

cursor = conn.cursor()

# 1. Find employees earning more than average salary
print("\n1. Employees earning more than average salary:")

cursor.execute("""
SELECT *
FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);
""")

for row in cursor.fetchall():
    print(row)


# 2. Find department with highest total salary
print("\n2. Department with highest total salary:")

cursor.execute("""
SELECT d.dept_name, SUM(e.salary) AS total_salary
FROM employees e
JOIN departments d
ON e.dept_id = d.dept_id
GROUP BY d.dept_id, d.dept_name
ORDER BY total_salary DESC
LIMIT 1;
""")

for row in cursor.fetchall():
    print(row)


# 3. Display employee with second highest salary
print("\n3. Employee with second highest salary:")

cursor.execute("""
SELECT *
FROM employees
WHERE salary = (
    SELECT MAX(salary)
    FROM employees
    WHERE salary < (
        SELECT MAX(salary)
        FROM employees
    )
);
""")

for row in cursor.fetchall():
    print(row)


# 4. Display employees working in same department as Amit
print("\n4. Employees working in the same department as Amit:")

cursor.execute("""
SELECT *
FROM employees
WHERE dept_id = (
    SELECT dept_id
    FROM employees
    WHERE emp_name = 'Amit'
);
""")

for row in cursor.fetchall():
    print(row)


cursor.close()
conn.close()