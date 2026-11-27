import sqlite3

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

print("Database Connected Successfully!")

# Create employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER,
    emp_name TEXT,
    dept_id INTEGER,
    salary INTEGER
)
""")

# Create departments table
cursor.execute("""
CREATE TABLE IF NOT EXISTS departments (
    dept_id INTEGER,
    dept_name TEXT
)
""")

# Insert departments
cursor.execute("SELECT COUNT(*) FROM departments")
if cursor.fetchone()[0] == 0:
    departments = [
        (1, "HR"),
        (2, "IT"),
        (3, "Finance")
    ]
    cursor.executemany(
        "INSERT INTO departments VALUES (?, ?)",
        departments
    )

# Insert employees
cursor.execute("SELECT COUNT(*) FROM employees")
if cursor.fetchone()[0] == 0:
    employees = [
        (1, "Isha", 2, 60000),
        (2, "Rahul", 1, 45000),
        (3, "Priya", 2, 55000),
        (4, "Aman", 3, 70000),
        (5, "Neha", 2, 48000),
        (6, "Riya", None, 52000)
    ]
    cursor.executemany(
        "INSERT INTO employees VALUES (?, ?, ?, ?)",
        employees
    )

conn.commit()

# 1. Display employee name with department name
print("\n1. Employee Name with Department Name:")

cursor.execute("""
SELECT employees.emp_name, departments.dept_name
FROM employees
LEFT JOIN departments
ON employees.dept_id = departments.dept_id
""")

for row in cursor.fetchall():
    print(row)

# 2. Display employees earning more than 50,000
print("\n2. Employees Earning More Than 50,000:")

cursor.execute("""
SELECT emp_name, salary
FROM employees
WHERE salary > 50000
""")

for row in cursor.fetchall():
    print(row)

# 3. Display department-wise total salary
print("\n3. Department-wise Total Salary:")

cursor.execute("""
SELECT departments.dept_name, SUM(employees.salary)
FROM employees
JOIN departments
ON employees.dept_id = departments.dept_id
GROUP BY departments.dept_id
""")

for row in cursor.fetchall():
    print(row)

# 4. Display departments with more than 2 employees
print("\n4. Departments With More Than 2 Employees:")

cursor.execute("""
SELECT departments.dept_name, COUNT(employees.emp_id)
FROM employees
JOIN departments
ON employees.dept_id = departments.dept_id
GROUP BY departments.dept_id
HAVING COUNT(employees.emp_id) > 2
""")

for row in cursor.fetchall():
    print(row)

# 5. Display employees without a department
print("\n5. Employees Without a Department:")

cursor.execute("""
SELECT emp_name
FROM employees
WHERE dept_id IS NULL
""")

for row in cursor.fetchall():
    print(row)

conn.close()

print("\nDatabase Connection Closed Successfully!")