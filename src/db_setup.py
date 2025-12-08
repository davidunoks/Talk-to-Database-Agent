import sqlite3
import random
from datetime import datetime, timedelta
import os

# Ensure data directory exists
if not os.path.exists('data'):
    os.makedirs('data')

# Connect to database (creates it if it doesn't exist)
db_path = 'data/ecommerce.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# 1. Create Tables
# Customers: Basic profile info
cursor.execute('''
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    email TEXT,
    signup_date DATE,
    loyalty_tier TEXT
)
''')

# Orders: Transactional data linked to customers
cursor.execute('''
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_name TEXT,
    amount REAL,
    order_date DATE,
    FOREIGN KEY (customer_id) REFERENCES customers (id)
)
''')

# 2. Seed Data (Generate Dummy Data)
print("--- Started Database Seeding ---")

tiers = ['Bronze', 'Silver', 'Gold']
products = ['Laptop', 'Mouse', 'Monitor', 'Keyboard', 'Headphones', 'Webcam', 'Desk Chair']

# Clear existing data to avoid duplicates if you run this twice
cursor.execute("DELETE FROM orders")
cursor.execute("DELETE FROM customers")

# Create 10 customers
print("Creating Customers...")
for i in range(1, 11):
    cursor.execute(
        "INSERT INTO customers (first_name, last_name, email, signup_date, loyalty_tier) VALUES (?, ?, ?, ?, ?)",
        (f"User{i}", f"Smith{i}", f"user{i}@example.com", "2023-01-15", random.choice(tiers))
    )

# Create 50 random orders linked to those customers
print("Creating Orders...")
for i in range(50):
    cust_id = random.randint(1, 10) # Pick a random customer ID (1-10)
    
    # Random date in the last year
    date = (datetime.now() - timedelta(days=random.randint(0, 365))).strftime('%Y-%m-%d')
    
    cursor.execute(
        "INSERT INTO orders (customer_id, product_name, amount, order_date) VALUES (?, ?, ?, ?)",
        (cust_id, random.choice(products), random.uniform(50, 1500), date)
    )

conn.commit()
conn.close()
print(f"--- Success! Database created at {db_path} ---")