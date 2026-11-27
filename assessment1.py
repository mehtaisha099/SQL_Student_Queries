import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

print("Database Connected Successfully!")

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER,
    name VARCHAR(50),
    department VARCHAR(30),
    year INTEGER,
    marks INTEGER
)
""")

print("Students Table Created Successfully!")

# Remove old records to avoid duplicates
cursor.execute("DELETE FROM students")

cursor.execute("""
INSERT INTO students VALUES
(1, 'isha', 'CSE', 1, 85),
(2, 'Amit', 'IT', 2, 70),
(3, 'Priya', 'CSE', 3, 92),
(4, 'Neha', 'ECE', 2, 65),
(5, 'Rahul', 'CSE', 4, 78),
(6, 'Karan', 'IT', 3, 95)
""")

conn.commit()

print("Student Records Inserted Successfully!")

# 1. Display All Records
print("\n1. All Student Records:")
cursor.execute("SELECT * FROM students")
print(cursor.fetchall())

# 2. Display Name and Department
print("\n2. Name and Department:")
cursor.execute("SELECT name, department FROM students")
print(cursor.fetchall())

# 3. Marks Greater Than 75
print("\n3. Students With Marks Greater Than 75:")
cursor.execute("SELECT * FROM students WHERE marks > 75")
print(cursor.fetchall())

# 4. Students From CSE
print("\n4. Students From CSE:")
cursor.execute("SELECT * FROM students WHERE department = 'CSE'")
print(cursor.fetchall())

# 5. Sort By Marks Descending
print("\n5. Students Sorted By Marks:")
cursor.execute("SELECT * FROM students ORDER BY marks DESC")
print(cursor.fetchall())

# 6. Top 3 Scorers
print("\n6. Top 3 Scorers:")
cursor.execute("SELECT * FROM students ORDER BY marks DESC LIMIT 3")
print(cursor.fetchall())

conn.close()

print("\nDatabase Connection Closed Successfully!")