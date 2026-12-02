import sqlite3

# Connect to database
conn = sqlite3.connect("company_db.db")
cursor = conn.cursor()

print("Database Connected Successfully!")

# --------------------------------------------------
# ADD HIRE DATE COLUMN
# --------------------------------------------------

cursor.execute("PRAGMA table_info(employees)")
columns = [row[1] for row in cursor.fetchall()]

if "hire_date" not in columns:
    cursor.execute("""
    ALTER TABLE employees
    ADD COLUMN hire_date TEXT
    """)

    # Add sample hire dates
    hire_dates = [
        ("2026-10-15", 1),
        ("2026-08-20", 2),
        ("2026-05-10", 3),
        ("2026-11-01", 4),
        ("2026-07-15", 5),
        ("2026-01-20", 6)
    ]

    for hire_date, emp_id in hire_dates:
        cursor.execute("""
        UPDATE employees
        SET hire_date = ?
        WHERE emp_id = ?
        """, (hire_date, emp_id))

    conn.commit()

print("Hire date column checked successfully!")


# --------------------------------------------------
# 1. FIND Nth HIGHEST SALARY
# --------------------------------------------------

print("\n1. Nth Highest Salary:")

n = 2

cursor.execute("""
SELECT DISTINCT salary
FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET ?
""", (n - 1,))

result = cursor.fetchone()

if result:
    print(f"{n}nd Highest Salary: ₹{result[0]}")
else:
    print("Salary not found.")


# --------------------------------------------------
# 2. REMOVE DUPLICATE RECORDS
# --------------------------------------------------

print("\n2. Remove Duplicate Records:")

cursor.execute("""
SELECT emp_name, dept_id, salary, COUNT(*)
FROM employees
GROUP BY emp_name, dept_id, salary
HAVING COUNT(*) > 1
""")

duplicates = cursor.fetchall()

if duplicates:
    print("Duplicate records found:")

    for row in duplicates:
        print(row)

    cursor.execute("""
    DELETE FROM employees
    WHERE emp_id NOT IN (
        SELECT MIN(emp_id)
        FROM employees
        GROUP BY emp_name, dept_id, salary
    )
    """)

    conn.commit()

    print("Duplicate records removed successfully.")

else:
    print("No duplicate records found.")


# --------------------------------------------------
# 3. FIND RECORDS COMMON IN TWO TABLES
# --------------------------------------------------

print("\n3. Records Common in Two Tables:")

cursor.execute("""
SELECT
    e.emp_id,
    e.emp_name,
    e.dept_id,
    d.dept_name
FROM employees e
INNER JOIN departments d
ON e.dept_id = d.dept_id
""")

results = cursor.fetchall()

for row in results:
    print(row)


# --------------------------------------------------
# 4. EMPLOYEES HIRED IN LAST 6 MONTHS
# --------------------------------------------------

print("\n4. Employees Hired in Last 6 Months:")

cursor.execute("""
SELECT
    emp_id,
    emp_name,
    hire_date
FROM employees
WHERE date(hire_date) >= date('now', '-6 months')
ORDER BY hire_date DESC
""")

results = cursor.fetchall()

if results:
    for row in results:
        print(row)
else:
    print("No employees hired in the last 6 months.")


# --------------------------------------------------
# 5. FIND CONTINUOUS DUPLICATE VALUES
# --------------------------------------------------

print("\n5. Continuous Duplicate Salary Values:")

cursor.execute("""
SELECT
    emp_id,
    emp_name,
    salary
FROM (
    SELECT
        emp_id,
        emp_name,
        salary,
        LAG(salary) OVER (ORDER BY emp_id) AS previous_salary
    FROM employees
)
WHERE salary = previous_salary
""")

results = cursor.fetchall()

if results:
    for row in results:
        print(row)
else:
    print("No continuous duplicate salary values found.")


# --------------------------------------------------
# CLOSE DATABASE
# --------------------------------------------------

conn.close()

print("\nDatabase Connection Closed Successfully!")