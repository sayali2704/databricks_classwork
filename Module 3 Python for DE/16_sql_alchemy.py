# Databricks notebook source
# MAGIC %md
# MAGIC While sqlite3 works well for demos, real-world data engineering needs abstraction: You might start with SQLite locally, then move to PostgreSQL or Databricks SQL. You don't want to rewrite every query when the backend changes.
# MAGIC
# MAGIC SQLAlchemy solves that problem - it provides:
# MAGIC
# MAGIC - A unified interface for all SQL databases
# MAGIC - Support for both raw SQL and ORM (Object Relational Mapping)
# MAGIC - Automatic connection management and parameter safety

# COMMAND ----------

import sqlite3

# Step 1: Connect to (or create) the database
conn = sqlite3.connect("retail.db")
cursor = conn.cursor()


# Step 2: Create tables
cursor.executescript("""
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS order_items;

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    city TEXT,
    signup_date TEXT
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    category TEXT,
    price REAL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER,
    order_date TEXT,
    total_amount REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE order_items (
    order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    item_total REAL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
""")

# Step 3: Insert sample data
cursor.executescript("""
INSERT INTO customers (customer_name, city, signup_date) VALUES
('Akash', 'Mumbai', '2023-01-12'),
('Priya', 'Delhi', '2023-02-20'),
('Rohan', 'Pune', '2023-03-05'),
('Neha', 'Bangalore', '2023-04-10'),
('Raj', 'Hyderabad', '2023-05-01');

INSERT INTO products (product_name, category, price) VALUES
('Laptop', 'Electronics', 70000),
('Smartphone', 'Electronics', 25000),
('Headphones', 'Accessories', 2000),
('T-shirt', 'Apparel', 800),
('Shoes', 'Footwear', 3000);

INSERT INTO orders (customer_id, order_date, total_amount) VALUES
(1, '2023-05-01', 72000),
(2, '2023-05-03', 27000),
(3, '2023-05-05', 3800),
(1, '2023-05-10', 800),
(4, '2023-05-12', 3200);

INSERT INTO order_items (order_id, product_id, quantity, item_total) VALUES
(1, 1, 1, 70000),
(1, 3, 1, 2000),
(2, 2, 1, 25000),
(2, 3, 1, 2000),
(3, 4, 2, 1600),
(3, 5, 1, 2200),
(4, 4, 1, 800),
(5, 5, 1, 3200);
""")

# Step 4: Commit and close
conn.commit()
conn.close()

print(" retail.db created successfully with sample data!")

