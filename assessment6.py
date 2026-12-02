import sqlite3

# Connect to database
conn = sqlite3.connect("company_db.db")
cursor = conn.cursor()

print("Database Connected Successfully!")

# Create accounts table
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    account_id INTEGER PRIMARY KEY,
    account_name TEXT NOT NULL,
    balance REAL NOT NULL
)
""")

# Clear old sample records
cursor.execute("DELETE FROM accounts")

# Insert initial accounts
cursor.execute("""
INSERT INTO accounts (account_id, account_name, balance)
VALUES
(1, 'Isha', 10000),
(2, 'Amit', 5000)
""")

conn.commit()

print("\nInitial Account Details:")
cursor.execute("SELECT * FROM accounts")
for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# 1. START TRANSACTION + INSERT RECORD
# --------------------------------------------------

print("\n--- Transaction: Insert Record ---")

try:
    conn.execute("BEGIN")

    cursor.execute("""
    INSERT INTO accounts (account_id, account_name, balance)
    VALUES (3, 'Priya', 7000)
    """)

    print("Record inserted successfully.")

    # Rollback the transaction
    conn.rollback()

    print("Transaction rolled back.")

except sqlite3.Error as e:
    conn.rollback()
    print("Error:", e)


# Check records after rollback
print("\nAccounts after ROLLBACK:")
cursor.execute("SELECT * FROM accounts")
for row in cursor.fetchall():
    print(row)


# --------------------------------------------------
# 2. COMMIT VALID TRANSACTION
# --------------------------------------------------

print("\n--- Valid Transaction ---")

try:
    conn.execute("BEGIN")

    cursor.execute("""
    INSERT INTO accounts (account_id, account_name, balance)
    VALUES (3, 'Priya', 7000)
    """)

    conn.commit()

    print("Valid transaction committed successfully.")

except sqlite3.Error as e:
    conn.rollback()
    print("Error:", e)


# --------------------------------------------------
# 3. MONEY TRANSFER USING TRANSACTION
# --------------------------------------------------

print("\n--- Money Transfer Transaction ---")

try:
    conn.execute("BEGIN")

    transfer_amount = 2000

    # Check sender balance
    cursor.execute("""
    SELECT balance
    FROM accounts
    WHERE account_id = 1
    """)

    sender_balance = cursor.fetchone()[0]

    if sender_balance >= transfer_amount:

        # Deduct money from Isha
        cursor.execute("""
        UPDATE accounts
        SET balance = balance - ?
        WHERE account_id = 1
        """, (transfer_amount,))

        # Add money to Amit
        cursor.execute("""
        UPDATE accounts
        SET balance = balance + ?
        WHERE account_id = 2
        """, (transfer_amount,))

        # Commit transaction
        conn.commit()

        print("Money transfer successful!")
        print("Transferred ₹2000 from Isha to Amit.")

    else:
        conn.rollback()
        print("Insufficient balance. Transaction rolled back.")

except sqlite3.Error as e:
    conn.rollback()
    print("Transfer failed.")
    print("Error:", e)


# --------------------------------------------------
# FINAL ACCOUNT DETAILS
# --------------------------------------------------

print("\nFinal Account Details:")

cursor.execute("""
SELECT * FROM accounts
""")

for row in cursor.fetchall():
    print(row)


conn.close()

print("\nDatabase Connection Closed Successfully!")