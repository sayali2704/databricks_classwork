# Databricks notebook source
# MAGIC %md
# MAGIC # Strings in Python - Cleaning, Formatting, and Preparing Data for Processing

# COMMAND ----------

# MAGIC %md
# MAGIC When you load data from files or APIs, almost everything arrives as a string - even numbers, timestamps, and identifiers.
# MAGIC  Before you can join, aggregate, or transform, you must clean and standardize text data.
# MAGIC
# MAGIC For example:
# MAGIC - "  USA  " → "USA"
# MAGIC - "John, Doe" → "John Doe"
# MAGIC - "2025/10/07" → 2025-10-07
# MAGIC
# MAGIC This is where Python's string operations shine.

# COMMAND ----------

# MAGIC %md
# MAGIC # 1. What Is a String?
# MAGIC
# MAGIC A string is a sequence of characters enclosed in quotes.

# COMMAND ----------

name = "John1"
greeting = 'Welcome to Databricks'
multiline = """This is
a multi-line
string."""

print(name)
print(greeting)
print(multiline)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Accessing and Slicing Strings
# MAGIC
# MAGIC Strings behave like lists of characters - you can access or slice parts of them.

# COMMAND ----------

word = "Databricks"

print(word[0])      # D
print(word[-1])     # s
print(word[0:4])    # Data
print(word[4:])     # bricks

# COMMAND ----------

# MAGIC %md
# MAGIC [:] syntax helps extract substrings - handy for column parsing (like splitting "2025-10-07" into "2025").

# COMMAND ----------

# MAGIC %md
# MAGIC ### String Immutability (But Reassignment possible)
# MAGIC Strings cannot be changed once created.

# COMMAND ----------

text = "data"

text[0] = 'D' # Error


# COMMAND ----------

text = "data"
# text[0] = 'D' Error
text = "Data"   #Reassignment

# COMMAND ----------

# MAGIC %md
# MAGIC ###  This is important when you clean data - you're always creating new strings, not editing in place.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Common String Methods for Data Cleaning
# MAGIC
# MAGIC strip()
# MAGIC lower()
# MAGIC upper()
# MAGIC replace()
# MAGIC split()
# MAGIC join()

# COMMAND ----------

# MAGIC %md
# MAGIC ###  Real-World Cleaning Example

# COMMAND ----------

names = ["  Akash ", "PRIYA ", " rOhan  ", "", "jOhn     "]

cleaned = []

for n in names:
    n = n.strip().title()   # Remove spaces, capitalize
    if n != "":
        cleaned.append(n)

print(cleaned)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Checking and Validating Strings

# COMMAND ----------

email = "user@example.com"
phone = "9876543210"

print(email.endswith(".com"))   # True
print(phone.isdigit())          # True
print(email.isalpha())          # False

if (phone.isdigit() and len(phone) == 10):
    print("Valid phone number")
else:
    print("Invalid phone number")

# COMMAND ----------

# MAGIC %md
# MAGIC # Removing Special Characters
# MAGIC
# MAGIC Sometimes data comes with unwanted punctuation, symbols, or hidden characters.

# COMMAND ----------

import re

text = "Hello@@ World##!!"
cleaned = re.sub(r'[^A-Za-z0-9 ]+', '', text)

print(text)
print(cleaned)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Formatting Strings (f-strings)
# MAGIC
# MAGIC f-strings allow you to embed variables inside text - great for logs and ETL messages.

# COMMAND ----------

table = "sales"
records = 2500
print(f"Loaded {records} records into {table} table.")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Combining String Operations
# MAGIC
# MAGIC Realistic scenario: cleaning file names before ingestion

# COMMAND ----------

files = [" Sales_Jan.CSV ", "sales_Feb.csv", "temp.txt"]

for f in files:
    cleaned = f.strip().lower().replace(".csv", "")
    if "sales" in cleaned:
        print("Valid file:", cleaned)
    else:
        print(" Skipped:", cleaned)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Multi-line Cleaning Example - Combining All Concepts

# COMMAND ----------

raw_data = [
    "   INFOSYS pvt ltd  ",
    "InfoSys   LTD",
    "infosys private limited",
    "   ",
]

cleaned_data = [
    re.sub(r'\s+', ' ', x.strip().title())
    for x in raw_data
    if x.strip() != ""
]

print(cleaned_data)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Strings are the first layer of cleaning before converting to structured types (int, float, date).Mastering these operations prepares you for pandas transformations next.

# COMMAND ----------

# MAGIC %md
# MAGIC Mini Practice Tasks
# MAGIC
# MAGIC - Remove extra spaces and convert all names to Title Case.
# MAGIC - Replace / with - in a list of date strings.
# MAGIC - Filter out invalid email addresses (not ending with .com).
# MAGIC - Clean a string of special characters using regex.
# MAGIC - Create a formatted log message:
# MAGIC        "Processed {count} records from {source}"
