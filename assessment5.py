import sqlite3

# Connect to database
conn = sqlite3.connect("company_db.db")
cursor = conn.cursor()

print("Database Connected Successfully!")

# Enable foreign key support
cursor.execute("PRAGMA foreign_keys = ON")

# 1. Create users table with PRIMARY KEY,
#    UNIQUE email and NOT NULL password
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    password TEXT NOT NULL
)
""")

print("Users table created successfully!")

# 2. Create orders table with FOREIGN KEY
#    between orders and users
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    order_date TEXT,
    amount REAL,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
)
""")

print("Orders table with foreign key created successfully!")

# 3. Create index on email column
cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_users_email
ON users(email)
""")

print("Index on email created successfully!")

# 4. Insert sample users
cursor.execute("""
INSERT OR IGNORE INTO users (user_id, name, email, password)
VALUES
(1, 'Isha', 'isha@gmail.com', 'isha123'),
(2, 'Amit', 'amit@gmail.com', 'amit123'),
(3, 'Priya', 'priya@gmail.com', 'priya123')
""")

# 5. Insert sample orders
cursor.execute("""
INSERT OR IGNORE INTO orders (order_id, user_id, order_date, amount)
VALUES
(1, 1, '2026-12-01', 1500),
(2, 1, '2026-12-02', 2500),
(3, 2, '2026-12-02', 1000),
(4, 3, '2026-12-02', 3000)
""")

# 6. Create view to display user order summary
cursor.execute("DROP VIEW IF EXISTS user_order_summary")

cursor.execute("""
CREATE VIEW user_order_summary AS
SELECT
    u.user_id,
    u.name,
    u.email,
    COUNT(o.order_id) AS total_orders,
    COALESCE(SUM(o.amount), 0) AS total_amount
FROM users u
LEFT JOIN orders o
ON u.user_id = o.user_id
GROUP BY u.user_id, u.name, u.email
""")

print("User order summary view created successfully!")

conn.commit()

# Display view
print("\nUser Order Summary:")
cursor.execute("SELECT * FROM user_order_summary")

for row in cursor.fetchall():
    print(row)

conn.close()

print("\nDatabase Connection Closed Successfully!")