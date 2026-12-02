import sqlite3

# ==================================================
# DATABASE CONNECTION
# ==================================================

conn = sqlite3.connect("mess_management.db")
cursor = conn.cursor()

# Enable foreign keys
cursor.execute("PRAGMA foreign_keys = ON")

print("Database Connected Successfully!")


# ==================================================
# 1. CREATE TABLES
# ==================================================

# Students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY,
    student_name TEXT NOT NULL,
    gender TEXT,
    course TEXT,
    city TEXT
)
""")

# Mess plans table
cursor.execute("""
CREATE TABLE IF NOT EXISTS mess_plans (
    plan_id INTEGER PRIMARY KEY,
    plan_name TEXT NOT NULL,
    monthly_fee REAL NOT NULL
)
""")

# Student subscriptions
cursor.execute("""
CREATE TABLE IF NOT EXISTS subscriptions (
    subscription_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    plan_id INTEGER NOT NULL,
    start_date TEXT NOT NULL,
    end_date TEXT,
    status TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (plan_id) REFERENCES mess_plans(plan_id)
)
""")

# Meals table
cursor.execute("""
CREATE TABLE IF NOT EXISTS meals (
    meal_id INTEGER PRIMARY KEY,
    meal_date TEXT NOT NULL,
    meal_type TEXT NOT NULL,
    menu TEXT NOT NULL
)
""")

# Meal attendance
cursor.execute("""
CREATE TABLE IF NOT EXISTS meal_attendance (
    attendance_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    meal_id INTEGER NOT NULL,
    attended TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (meal_id) REFERENCES meals(meal_id)
)
""")

# Payments table
cursor.execute("""
CREATE TABLE IF NOT EXISTS payments (
    payment_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    amount REAL NOT NULL,
    payment_date TEXT NOT NULL,
    payment_status TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(student_id)
)
""")

print("Tables created successfully!")


# ==================================================
# 2. INSERT SAMPLE DATA
# ==================================================

# Clear old data
cursor.execute("DELETE FROM meal_attendance")
cursor.execute("DELETE FROM payments")
cursor.execute("DELETE FROM subscriptions")
cursor.execute("DELETE FROM meals")
cursor.execute("DELETE FROM mess_plans")
cursor.execute("DELETE FROM students")


# Students
students = [
    (1, "Isha", "Female", "BCA", "Valsad"),
    (2, "Amit", "Male", "BCA", "Surat"),
    (3, "Priya", "Female", "BBA", "Mumbai"),
    (4, "Rahul", "Male", "BCom", "Ahmedabad"),
    (5, "Neha", "Female", "BCA", "Vadodara"),
    (6, "Karan", "Male", "BTech", "Surat"),
    (7, "Riya", "Female", "BBA", "Valsad"),
    (8, "Arjun", "Male", "BCA", "Rajkot")
]

cursor.executemany("""
INSERT INTO students
(student_id, student_name, gender, course, city)
VALUES (?, ?, ?, ?, ?)
""", students)


# Mess plans
plans = [
    (1, "Basic Plan", 2500),
    (2, "Standard Plan", 3500),
    (3, "Premium Plan", 5000)
]

cursor.executemany("""
INSERT INTO mess_plans
(plan_id, plan_name, monthly_fee)
VALUES (?, ?, ?)
""", plans)


# Subscriptions
subscriptions = [
    (1, 1, 2, "2026-07-01", "2026-12-31", "Active"),
    (2, 2, 1, "2026-08-01", "2026-12-31", "Active"),
    (3, 3, 3, "2026-07-01", "2026-12-31", "Active"),
    (4, 4, 2, "2026-09-01", "2026-12-31", "Active"),
    (5, 5, 3, "2026-07-01", "2026-12-31", "Active"),
    (6, 6, 2, "2026-08-01", "2026-12-31", "Active"),
    (7, 7, 1, "2026-10-01", "2026-12-31", "Active"),
    (8, 8, 2, "2026-07-01", "2026-09-30", "Expired")
]

cursor.executemany("""
INSERT INTO subscriptions
(subscription_id, student_id, plan_id, start_date, end_date, status)
VALUES (?, ?, ?, ?, ?, ?)
""", subscriptions)


# Meals
meals = [
    (1, "2026-12-01", "Breakfast", "Poha, Tea"),
    (2, "2026-12-01", "Lunch", "Dal, Rice, Roti, Sabzi"),
    (3, "2026-12-01", "Dinner", "Paneer, Roti, Rice"),
    (4, "2026-12-02", "Breakfast", "Paratha, Curd"),
    (5, "2026-12-02", "Lunch", "Rajma, Rice, Salad"),
    (6, "2026-12-02", "Dinner", "Dal, Roti, Sabzi")
]

cursor.executemany("""
INSERT INTO meals
(meal_id, meal_date, meal_type, menu)
VALUES (?, ?, ?, ?)
""", meals)


# Attendance
attendance = [
    (1, 1, 1, "Yes"),
    (2, 2, 1, "Yes"),
    (3, 3, 1, "No"),
    (4, 4, 1, "Yes"),
    (5, 5, 1, "Yes"),

    (6, 1, 2, "Yes"),
    (7, 2, 2, "Yes"),
    (8, 3, 2, "Yes"),
    (9, 4, 2, "No"),
    (10, 5, 2, "Yes"),

    (11, 1, 3, "Yes"),
    (12, 2, 3, "No"),
    (13, 3, 3, "Yes"),
    (14, 4, 3, "Yes"),
    (15, 5, 3, "Yes"),

    (16, 1, 4, "Yes"),
    (17, 2, 4, "Yes"),
    (18, 3, 4, "Yes"),
    (19, 4, 4, "Yes"),
    (20, 5, 4, "No")
]

cursor.executemany("""
INSERT INTO meal_attendance
(attendance_id, student_id, meal_id, attended)
VALUES (?, ?, ?, ?)
""", attendance)


# Payments
payments = [
    (1, 1, 3500, "2026-07-01", "Paid"),
    (2, 2, 2500, "2026-08-01", "Paid"),
    (3, 3, 5000, "2026-07-01", "Paid"),
    (4, 4, 3500, "2026-09-01", "Paid"),
    (5, 5, 5000, "2026-07-01", "Paid"),
    (6, 6, 3500, "2026-08-01", "Paid"),
    (7, 7, 2500, "2026-10-01", "Pending"),
    (8, 8, 3500, "2026-07-01", "Paid")
]

cursor.executemany("""
INSERT INTO payments
(payment_id, student_id, amount, payment_date, payment_status)
VALUES (?, ?, ?, ?, ?)
""", payments)

conn.commit()

print("Sample data inserted successfully!")


# ==================================================
# 3. BUSINESS QUERIES
# ==================================================

# --------------------------------------------------
# QUERY 1: Display all students
# --------------------------------------------------

print("\n1. All Students:")

cursor.execute("""
SELECT *
FROM students
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# QUERY 2: Display active subscriptions
# --------------------------------------------------

print("\n2. Active Subscriptions:")

cursor.execute("""
SELECT
    s.student_name,
    m.plan_name,
    m.monthly_fee,
    sub.start_date
FROM students s
JOIN subscriptions sub
ON s.student_id = sub.student_id
JOIN mess_plans m
ON sub.plan_id = m.plan_id
WHERE sub.status = 'Active'
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# QUERY 3: Students using Premium Plan
# --------------------------------------------------

print("\n3. Students Using Premium Plan:")

cursor.execute("""
SELECT s.student_name, m.plan_name
FROM students s
JOIN subscriptions sub
ON s.student_id = sub.student_id
JOIN mess_plans m
ON sub.plan_id = m.plan_id
WHERE m.plan_name = 'Premium Plan'
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# QUERY 4: Total students in each plan
# --------------------------------------------------

print("\n4. Students Per Mess Plan:")

cursor.execute("""
SELECT
    m.plan_name,
    COUNT(sub.student_id) AS total_students
FROM mess_plans m
LEFT JOIN subscriptions sub
ON m.plan_id = sub.plan_id
GROUP BY m.plan_id, m.plan_name
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# QUERY 5: Total revenue from payments
# --------------------------------------------------

print("\n5. Total Revenue:")

cursor.execute("""
SELECT SUM(amount)
FROM payments
WHERE payment_status = 'Paid'
""")

print(cursor.fetchone()[0])


# --------------------------------------------------
# QUERY 6: Pending payments
# --------------------------------------------------

print("\n6. Pending Payments:")

cursor.execute("""
SELECT
    s.student_name,
    p.amount,
    p.payment_date
FROM students s
JOIN payments p
ON s.student_id = p.student_id
WHERE p.payment_status = 'Pending'
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# QUERY 7: Students with total attendance
# --------------------------------------------------

print("\n7. Student Attendance Count:")

cursor.execute("""
SELECT
    s.student_name,
    COUNT(a.attendance_id) AS total_meals_attended
FROM students s
JOIN meal_attendance a
ON s.student_id = a.student_id
WHERE a.attended = 'Yes'
GROUP BY s.student_id, s.student_name
ORDER BY total_meals_attended DESC
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# QUERY 8: Students with low attendance
# --------------------------------------------------

print("\n8. Students With Low Attendance:")

cursor.execute("""
SELECT
    s.student_name,
    COUNT(a.attendance_id) AS meals_attended
FROM students s
JOIN meal_attendance a
ON s.student_id = a.student_id
WHERE a.attended = 'Yes'
GROUP BY s.student_id, s.student_name
HAVING COUNT(a.attendance_id) < 3
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# QUERY 9: Meal-wise attendance
# --------------------------------------------------

print("\n9. Meal-wise Attendance:")

cursor.execute("""
SELECT
    m.meal_type,
    COUNT(a.attendance_id) AS students_attended
FROM meals m
JOIN meal_attendance a
ON m.meal_id = a.meal_id
WHERE a.attended = 'Yes'
GROUP BY m.meal_id, m.meal_type
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# QUERY 10: Most popular meal
# --------------------------------------------------

print("\n10. Most Popular Meal:")

cursor.execute("""
SELECT
    m.meal_type,
    m.meal_date,
    COUNT(a.attendance_id) AS attendance_count
FROM meals m
JOIN meal_attendance a
ON m.meal_id = a.meal_id
WHERE a.attended = 'Yes'
GROUP BY m.meal_id
ORDER BY attendance_count DESC
LIMIT 1
""")

print(cursor.fetchone())


# --------------------------------------------------
# QUERY 11: Revenue by plan
# --------------------------------------------------

print("\n11. Revenue By Mess Plan:")

cursor.execute("""
SELECT
    m.plan_name,
    SUM(p.amount) AS revenue
FROM mess_plans m
JOIN subscriptions sub
ON m.plan_id = sub.plan_id
JOIN payments p
ON sub.student_id = p.student_id
WHERE p.payment_status = 'Paid'
GROUP BY m.plan_id, m.plan_name
ORDER BY revenue DESC
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# QUERY 12: Students from Surat
# --------------------------------------------------

print("\n12. Students From Surat:")

cursor.execute("""
SELECT student_name, course
FROM students
WHERE city = 'Surat'
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# QUERY 13: Students without active subscription
# --------------------------------------------------

print("\n13. Students Without Active Subscription:")

cursor.execute("""
SELECT s.student_name
FROM students s
LEFT JOIN subscriptions sub
ON s.student_id = sub.student_id
AND sub.status = 'Active'
WHERE sub.subscription_id IS NULL
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# QUERY 14: Total paid amount per student
# --------------------------------------------------

print("\n14. Total Paid Amount Per Student:")

cursor.execute("""
SELECT
    s.student_name,
    COALESCE(SUM(p.amount), 0) AS total_paid
FROM students s
LEFT JOIN payments p
ON s.student_id = p.student_id
AND p.payment_status = 'Paid'
GROUP BY s.student_id, s.student_name
ORDER BY total_paid DESC
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# QUERY 15: Students who paid more than 3000
# --------------------------------------------------

print("\n15. Students Who Paid More Than ₹3000:")

cursor.execute("""
SELECT
    s.student_name,
    SUM(p.amount) AS total_paid
FROM students s
JOIN payments p
ON s.student_id = p.student_id
WHERE p.payment_status = 'Paid'
GROUP BY s.student_id, s.student_name
HAVING SUM(p.amount) > 3000
""")

for row in cursor.fetchall():
    print(row)


# ==================================================
# 4. QUERY OPTIMIZATION
# ==================================================

print("\n========================================")
print("QUERY OPTIMIZATION")
print("========================================")


# --------------------------------------------------
# OPTIMIZATION 1
# Index on subscriptions.student_id
# --------------------------------------------------

print("\nOptimization 1: Subscription Search")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_subscription_student
ON subscriptions(student_id)
""")

cursor.execute("""
EXPLAIN QUERY PLAN
SELECT *
FROM subscriptions
WHERE student_id = 1
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# OPTIMIZATION 2
# Index on payments.student_id
# --------------------------------------------------

print("\nOptimization 2: Payment Search")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_payment_student
ON payments(student_id)
""")

cursor.execute("""
EXPLAIN QUERY PLAN
SELECT *
FROM payments
WHERE student_id = 1
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# OPTIMIZATION 3
# Index on meal_attendance.student_id
# --------------------------------------------------

print("\nOptimization 3: Attendance Search")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_attendance_student
ON meal_attendance(student_id)
""")

cursor.execute("""
EXPLAIN QUERY PLAN
SELECT *
FROM meal_attendance
WHERE student_id = 1
""")

for row in cursor.fetchall():
    print(row)


conn.commit()

print("\n3 queries optimized using indexes.")


# ==================================================
# CLOSE DATABASE
# ==================================================

conn.close()

print("\nDatabase Connection Closed Successfully!")