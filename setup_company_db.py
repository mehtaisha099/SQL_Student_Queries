import sqlite3

# Connect to database
conn = sqlite3.connect("company_db.db")
cursor = conn.cursor()

print("Database Connected Successfully!")


# Create departments table
cursor.execute("""
CREATE TABLE IF NOT EXISTS departments (
    dept_id INTEGER PRIMARY KEY,
    dept_name TEXT NOT NULL
)
""")


# Create employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY,
    emp_name TEXT NOT NULL,
    dept_id INTEGER,
    salary INTEGER,
    FOREIGN KEY (dept_id) REFERENCES departments(dept_id)
)
""")


# Insert departments
cursor.execute("""
INSERT OR IGNORE INTO departments (dept_id, dept_name)
VALUES
(1, 'HR'),
(2, 'IT'),
(3, 'Finance'),
(4, 'Marketing')
""")


# Insert employees
cursor.execute("""
INSERT OR IGNORE INTO employees (emp_id, emp_name, dept_id, salary)
VALUES
(1, 'Amit', 2, 60000),
(2, 'Rahul', 2, 75000),
(3, 'Priya', 1, 50000),
(4, 'Neha', 3, 90000),
(5, 'Karan', 3, 65000),
(6, 'Riya', 4, 55000)
""")


conn.commit()

print("Tables and sample data created successfully!")

conn.close()

print("Database Connection Closed Successfully!")