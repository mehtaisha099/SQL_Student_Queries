import sqlite3

# Connect to database
conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

print("Database Connected Successfully!")

# Create tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT,
    amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    price REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS order_items (
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
""")

# Clear old sample data
cursor.execute("DELETE FROM order_items")
cursor.execute("DELETE FROM orders")
cursor.execute("DELETE FROM products")
cursor.execute("DELETE FROM customers")

# Insert customers
cursor.executemany("""
INSERT INTO customers (customer_id, name, city)
VALUES (?, ?, ?)
""", [
    (1, "Isha", "Valsad"),
    (2, "Amit", "Surat"),
    (3, "Priya", "Mumbai"),
    (4, "Rahul", "Ahmedabad"),
    (5, "Neha", "Vadodara"),
    (6, "Karan", "Surat")
])

# Insert products
cursor.executemany("""
INSERT INTO products (product_id, product_name, price)
VALUES (?, ?, ?)
""", [
    (1, "Laptop", 50000),
    (2, "Mobile", 25000),
    (3, "Headphones", 5000),
    (4, "Keyboard", 3000),
    (5, "Mouse", 2000)
])

# Insert orders
cursor.executemany("""
INSERT INTO orders (order_id, customer_id, order_date, amount)
VALUES (?, ?, ?, ?)
""", [
    (1, 1, "2026-01-15", 55000),
    (2, 2, "2026-01-20", 30000),
    (3, 1, "2026-02-10", 25000),
    (4, 3, "2026-02-15", 60000),
    (5, 2, "2026-03-05", 40000),
    (6, 4, "2026-03-20", 55000),
    (7, 3, "2026-04-10", 30000),
    (8, 5, "2026-04-15", 20000),
    (9, 1, "2026-05-01", 35000),
    (10, 2, "2026-05-20", 25000)
])

# Insert order items
cursor.executemany("""
INSERT INTO order_items (order_id, product_id, quantity)
VALUES (?, ?, ?)
""", [
    (1, 1, 1),
    (1, 3, 1),
    (2, 2, 1),
    (2, 5, 2),
    (3, 2, 1),
    (4, 1, 1),
    (4, 3, 2),
    (5, 2, 1),
    (6, 1, 1),
    (6, 4, 2),
    (7, 2, 1),
    (8, 3, 4),
    (9, 1, 1),
    (10, 2, 1)
])

conn.commit()

# --------------------------------------------------
# 1. TOTAL ORDERS PER CUSTOMER
# --------------------------------------------------

print("\n1. Total Orders Per Customer:")

cursor.execute("""
SELECT
    c.name,
    COUNT(o.order_id) AS total_orders
FROM customers c
LEFT JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# 2. CUSTOMERS WHO NEVER PLACED AN ORDER
# --------------------------------------------------

print("\n2. Customers Who Never Placed an Order:")

cursor.execute("""
SELECT c.name
FROM customers c
LEFT JOIN orders o
ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# 3. HIGHEST SELLING PRODUCT
# --------------------------------------------------

print("\n3. Highest Selling Product:")

cursor.execute("""
SELECT
    p.product_name,
    SUM(oi.quantity) AS total_quantity
FROM products p
JOIN order_items oi
ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name
ORDER BY total_quantity DESC
LIMIT 1
""")

print(cursor.fetchone())


# --------------------------------------------------
# 4. MONTHLY SALES REPORT
# --------------------------------------------------

print("\n4. Monthly Sales Report:")

cursor.execute("""
SELECT
    strftime('%Y-%m', order_date) AS month,
    SUM(amount) AS total_sales
FROM orders
GROUP BY month
ORDER BY month
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# 5. CUSTOMERS WITH TOTAL PURCHASE > ₹50,000
# --------------------------------------------------

print("\n5. Customers With Total Purchase Greater Than ₹50,000:")

cursor.execute("""
SELECT
    c.name,
    SUM(o.amount) AS total_purchase
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.name
HAVING SUM(o.amount) > 50000
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# 6. TOP 3 CITIES BY REVENUE
# --------------------------------------------------

print("\n6. Top 3 Cities By Revenue:")

cursor.execute("""
SELECT
    c.city,
    SUM(o.amount) AS revenue
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.city
ORDER BY revenue DESC
LIMIT 3
""")

for row in cursor.fetchall():
    print(row)


conn.close()

print("\nDatabase Connection Closed Successfully!")