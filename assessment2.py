import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

print("Database Connected Successfully!")

# Question 1: Count Total Students
cursor.execute("SELECT COUNT(*) FROM students")
result = cursor.fetchone()
print("\n1. Total Number of Students:", result[0])

# Question 2: Average Marks
cursor.execute("SELECT AVG(marks) FROM students")
result = cursor.fetchone()
print("\n2. Average Marks:", result[0])

# Question 3: Highest and Lowest Marks
cursor.execute("SELECT MAX(marks), MIN(marks) FROM students")
result = cursor.fetchone()
print("\n3. Highest Marks:", result[0])
print("Lowest Marks:", result[1])

# Question 4: Department-wise Average
cursor.execute("""
SELECT department, AVG(marks)
FROM students
GROUP BY department
""")

result = cursor.fetchall()

print("\n4. Department-wise Average Marks:")
for row in result:
    print(row)

# Question 5: Departments Where Average Marks > 70
cursor.execute("""
SELECT department, AVG(marks)
FROM students
GROUP BY department
HAVING AVG(marks) > 70
""")

result = cursor.fetchall()

print("\n5. Departments Where Average Marks > 70:")
for row in result:
    print(row)

# Close Database
conn.close()

print("\nDatabase Connection Closed Successfully!")