import sqlite3

# Connect to database
conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

print("Database Connected Successfully!")


# --------------------------------------------------
# 1. ADD INDEX ON orders.customer_id
# --------------------------------------------------

print("\n1. Creating Index on orders.customer_id:")

cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_orders_customer_id
ON orders(customer_id)
""")

conn.commit()

print("Index created successfully!")


# --------------------------------------------------
# 2. USE EXPLAIN QUERY PLAN
# --------------------------------------------------

print("\n2. EXPLAIN QUERY PLAN:")

cursor.execute("""
EXPLAIN QUERY PLAN
SELECT *
FROM orders
WHERE customer_id = 1
""")

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# 3. OPTIMIZE A SLOW JOIN QUERY
# --------------------------------------------------

print("\n3. Query Plan Before Optimization:")

slow_query = """
SELECT c.name, c.city, o.order_id, o.amount
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
WHERE c.city = 'Surat'
"""

cursor.execute("EXPLAIN QUERY PLAN " + slow_query)

for row in cursor.fetchall():
    print(row)


# Create index to improve JOIN performance
cursor.execute("""
CREATE INDEX IF NOT EXISTS idx_orders_customer_id
ON orders(customer_id)
""")

conn.commit()


print("\nOptimized Query:")

optimized_query = """
SELECT c.name, c.city, o.order_id, o.amount
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
WHERE c.city = 'Surat'
"""

cursor.execute(optimized_query)

for row in cursor.fetchall():
    print(row)


print("\n3. Query Plan After Optimization:")

cursor.execute("EXPLAIN QUERY PLAN " + optimized_query)

for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# 4. WHEN INDEX SHOULD NOT BE USED
# --------------------------------------------------

print("\n4. When Index Should NOT Be Used:")

print("""
An index should not always be used.

1. Small tables:
   For small tables, a full table scan can be faster.

2. Columns with very few unique values:
   Example: gender or status columns.

3. Frequently updated columns:
   Indexes need to be updated whenever data changes.

4. Too many indexes:
   Too many indexes increase INSERT, UPDATE and DELETE time.

5. Queries returning most of the table:
   If a query needs most records, scanning the table may be faster.
""")


conn.close()

print("Database Connection Closed Successfully!")