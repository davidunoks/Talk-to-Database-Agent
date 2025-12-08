import sqlite3

# Connect to the database
conn = sqlite3.connect('data/ecommerce.db')
cursor = conn.cursor()

# Check Customers
print("\n--- FIRST 3 CUSTOMERS ---")
cursor.execute("SELECT * FROM customers LIMIT 3")
for row in cursor.fetchall():
    print(row)

# Check Orders
print("\n--- FIRST 3 ORDERS ---")
cursor.execute("SELECT * FROM orders LIMIT 3")
for row in cursor.fetchall():
    print(row)

conn.close()