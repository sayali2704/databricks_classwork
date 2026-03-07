# Databricks notebook source
# MAGIC %md
# MAGIC # Foundation Python Day 2 - Variables & Data Types

# COMMAND ----------

# MAGIC %md
# MAGIC When we begin learning Python, our first goal isn't to memorize syntax - it's to learn how to think in terms of data.
# MAGIC
# MAGIC  Every program you'll ever write - whether it cleans millions of rows in a data lake or loads an API into a warehouse - begins with one simple idea:
# MAGIC
# MAGIC ### "Store something, name it meaningfully, and use it purposefully."
# MAGIC
# MAGIC That's what variables and data types are all about.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Variables - Naming the Data You Work With

# COMMAND ----------

# MAGIC %md
# MAGIC A variable is like a labeled container on your data engineer's workbench.
# MAGIC
# MAGIC You decide what to store in it - a number, a name, a list, a table - and Python remembers it for you.

# COMMAND ----------

# A few examples of variables
company_name = "Acme"
num_employees = 500
revenue_in_millions = 20.5
is_partnered_with_databricks = True

# COMMAND ----------



# COMMAND ----------

# Print what is stored

print(company_name)
print(num_employees)
print(revenue_in_millions)
print(is_partnered_with_databricks)

# COMMAND ----------

# MAGIC %md
# MAGIC Each of these is a tiny unit of memory holding some data. Notice how natural the naming feels - company_name, num_employees, revenue_in_millions.
# MAGIC
# MAGIC  Good naming is the first sign of a thoughtful engineer.

# COMMAND ----------

# MAGIC %md
# MAGIC # Data Types - The Nature of the Value Inside
# MAGIC
# MAGIC Every variable has a type, just like every column in a database table.
# MAGIC If you've ever seen a schema like this:

# COMMAND ----------

# MAGIC %md
# MAGIC You already understand data types - they describe what kind of data lives in each variable.
# MAGIC
# MAGIC Let's explore the most common ones you'll use daily as a data engineer.

# COMMAND ----------

# MAGIC %md
# MAGIC # Integers (int)
# MAGIC
# MAGIC Whole numbers - no decimals. Used for counts, IDs, and indexes.

# COMMAND ----------

order_count = 120
year = 2025

print(type(order_count))
print(type(year))

# COMMAND ----------

# MAGIC %md
# MAGIC Whenever you're counting records, customers, or rows - you're dealing with integers.

# COMMAND ----------

# MAGIC %md
# MAGIC # Floating-Point Numbers (float)
# MAGIC
# MAGIC Numbers with decimals - used for precision values like revenue, percentages, or averages.

# COMMAND ----------

average_order_value = 245.75
discount_rate = 0.15

# COMMAND ----------

# MAGIC %md
# MAGIC If you mix integers and floats in an expression, Python automatically promotes the result to a float:

# COMMAND ----------

total_revenue = order_count * average_order_value

print(total_revenue)
print(type(total_revenue))

# COMMAND ----------

# MAGIC %md
# MAGIC This is why you can safely perform mathematical operations without worrying too much about precision - Python handles it gracefully for you.

# COMMAND ----------

# MAGIC %md
# MAGIC # Strings (str)
# MAGIC
# MAGIC Strings hold text - everything inside quotes.
# MAGIC  In data terms, this could be customer names, categories, or IDs.

# COMMAND ----------

customer_name = "Akash W"
region = 'India'

# COMMAND ----------

# MAGIC %md
# MAGIC Strings can be combined (concatenated) easily:

# COMMAND ----------

greeting = "Hello, " + customer_name
print(greeting)
# Output: Hello, Akash W

# COMMAND ----------

# MAGIC %md
# MAGIC They're also the most common data type in ETL work - think of all the product names, city codes, or log messages you handle every day.

# COMMAND ----------

# MAGIC %md
# MAGIC # Booleans (bool)
# MAGIC
# MAGIC Booleans represent truth values - True or False.
# MAGIC  They help you control logic, filter data, or validate rules.

# COMMAND ----------

is_active_customer = True
has_unpaid_invoices = False

# COMMAND ----------

# MAGIC %md
# MAGIC You'll use booleans extensively while building conditions and data quality checks.

# COMMAND ----------

# MAGIC %md
# MAGIC # Lists (list)
# MAGIC
# MAGIC A list is an ordered collection of items.
# MAGIC  Imagine a to-do list or a queue of datasets to process - that's what a list feels like.

# COMMAND ----------

countries = ["India", "USA", "Brazil", "Germany"]
print(countries[0])   # Access first element

print(countries)

# COMMAND ----------

# MAGIC %md
# MAGIC Lists are mutable, meaning you can add or remove elements.

# COMMAND ----------

countries.append("Australia")
print(countries)

# COMMAND ----------

# MAGIC %md
# MAGIC # Tuples (tuple)
# MAGIC
# MAGIC Tuples are like lists, but immutable - once created, they cannot change.
# MAGIC  That's perfect for storing fixed configurations, constants, or coordinates.

# COMMAND ----------

db_config = ("server01", "1433", "read_only_user")
print(db_config[0])  # Access first element

# COMMAND ----------

# MAGIC %md
# MAGIC Tuples keep your constants safe from accidental modification during code execution.

# COMMAND ----------

# MAGIC %md
# MAGIC # Dictionaries (dict)
# MAGIC
# MAGIC Dictionaries store data as key-value pairs - like a small lookup table or configuration map.

# COMMAND ----------

customer = {
    "id": 101,
    "name": "Ravi Sharma",
    "city": "Pune",
    "loyalty_points": 1200
}

print(customer)

# COMMAND ----------

# MAGIC %md
# MAGIC They're incredibly useful when working with structured or JSON-like data - which you'll encounter everywhere in APIs and logs.

# COMMAND ----------

# MAGIC %md
# MAGIC They're incredibly useful when working with structured or JSON-like data - which you'll encounter everywhere in APIs and logs.
# MAGIC
# MAGIC To access data, you use the key:

# COMMAND ----------

print(customer["city"])  # Output: Pune

# COMMAND ----------

# MAGIC %md
# MAGIC ### In a data engineering pipeline, dictionaries are often used for:
# MAGIC     
# MAGIC - Holding file mappings
# MAGIC - Storing metadata
# MAGIC - Passing configuration to functions

# COMMAND ----------

# MAGIC %md
# MAGIC # Sets (set)
# MAGIC
# MAGIC Sets are unordered collections of unique elements.
# MAGIC
# MAGIC  They help you find distinct values or eliminate duplicates - an essential data-cleaning step.

# COMMAND ----------

customer_ids = [101, 102, 103, 101, 102]
unique_customers = set(customer_ids)
print(unique_customers)
# Output: {101, 102, 103}

# COMMAND ----------

# MAGIC %md
# MAGIC You'll appreciate sets when deduplicating IDs or comparing lists of values between systems.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Why Understanding These Types Matters
# MAGIC
# MAGIC In your future as a data engineer, you'll work with structured and unstructured data - often messy, inconsistent, and huge in scale.
# MAGIC  The first step to taming that chaos is knowing what kind of data you're dealing with and what operations it allows.
# MAGIC
# MAGIC - Numbers can be aggregated.
# MAGIC - Strings can be cleaned or split.
# MAGIC - Lists can be iterated.
# MAGIC - Dictionaries can be mapped.
# MAGIC - Sets can be deduplicated.
# MAGIC
# MAGIC The stronger your understanding of data types, the cleaner your transformations and the fewer your debugging nightmares.

# COMMAND ----------

# MAGIC %md
# MAGIC # Practice Exercise for the Day
# MAGIC
# MAGIC If you want to internalize today's concept, open a notebook and try this:
# MAGIC
# MAGIC - Create one variable of each type we discussed.
# MAGIC - Print them and check their type using type().
# MAGIC - Try combining or transforming them - see what works and what doesn't.
# MAGIC
# MAGIC This gentle play is how your intuition for data in Python will grow.

# COMMAND ----------

# MAGIC %md
# MAGIC Looking Ahead
# MAGIC
# MAGIC Tomorrow, in Day 3 - Operators and Expressions, we'll start working with these variables - performing calculations, comparisons, and logical operations that will become the heart of your data transformations later on.
# MAGIC
# MAGIC You'll begin to see how these boxes of data interact - how one type flows into another - and how you can start building small, meaningful transformations that mirror what happens inside a real data pipeline

# COMMAND ----------

# MAGIC %md
# MAGIC # Variables are your way of naming the world, and data types are your way of understanding it.
