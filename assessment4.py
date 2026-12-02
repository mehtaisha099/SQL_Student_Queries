import sqlite3

# Database Connection
conn = sqlite3.connect("company_db.db")
cursor = conn.cursor()

print("Database Connected Successfully!")


# 1. Find Employees Earning More Than Average Salary

print("\n1. Employees Earning More Than Average Salary:")

cursor.execute("""
SELECT emp_name, salary
FROM employees
WHERE salary > (
    SELECT AVG(salary)
    FROM employees
)
""")

for row in cursor.fetchall():
    print(row)


# 2. Find Department with Highest Total Salary

print("\n2. Department with Highest Total Salary:")

cursor.execute("""
SELECT dept_name, total_salary
FROM (
    SELECT departments.dept_name,
           SUM(employees.salary) AS total_salary
    FROM employees
    INNER JOIN departments
    ON employees.dept_id = departments.dept_id
    GROUP BY departments.dept_id
)
WHERE total_salary = (
    SELECT MAX(total_salary)
    FROM (
        SELECT SUM(salary) AS total_salary
        FROM employees
        WHERE dept_id IS NOT NULL
        GROUP BY dept_id
    )
)
""")

for row in cursor.fetchall():
    print(row)


# 3. Display Employee with Second Highest Salary

print("\n3. Employee with Second Highest Salary:")

cursor.execute("""
SELECT emp_name, salary
FROM employees
WHERE salary = (
    SELECT MAX(salary)
    FROM employees
    WHERE salary < (
        SELECT MAX(salary)
        FROM employees
    )
)
""")

for row in cursor.fetchall():
    print(row)


# 4. Display Employees Working in Same Department as Amit

print("\n4. Employees Working in Same Department as Amit:")

cursor.execute("""
SELECT emp_name, dept_id
FROM employees
WHERE dept_id = (
    SELECT dept_id
    FROM employees
    WHERE emp_name = 'Amit'
)
""")

for row in cursor.fetchall():
    print(row)


# Close Database Connection
conn.close()

print("\nDatabase Connection Closed Successfully!")