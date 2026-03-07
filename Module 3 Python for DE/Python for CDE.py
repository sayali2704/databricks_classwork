# Databricks notebook source
# MAGIC %md
# MAGIC As a Senior Data Engineer, I’ve spent years optimizing data pipelines, processing massive datasets, and ensuring scalable and efficient workflows. Python has been my go-to language for data engineering due to its rich ecosystem, performance optimizations, and seamless integration with cloud services.
# MAGIC
# MAGIC If you’re a data engineer, mastering Python is non-negotiable. In this article, I’ll cover the core Python concepts that every data engineer must know, along with real-world code examples, including beginner-friendly ones to help those new to Python.

# COMMAND ----------

# MAGIC %md
# MAGIC ## Good to start with Basics

# COMMAND ----------

# MAGIC %md
# MAGIC ###  1.1 Variables and Data Types

# COMMAND ----------

name = "Alice"  # String
age = 30         # Integer
salary = 75000.50  # Float
is_employee = True  # Boolean

print(name, age, salary, is_employee)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1.2 Type Csting

# COMMAND ----------

age_str = str(age)
salary_str = str(salary)

print(age_str)
print(salary_str)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 1.2 Conditional Statements

# COMMAND ----------

# Using if-else conditions
if age > 25:
    print("Eligible for senior role")
else:
    print("Entry-level role")

# COMMAND ----------

#if, elif, else — Categorizing Values

# COMMAND ----------

salary = 95000

if salary > 100000:
    risk = "High"
elif 50000 <= salary <= 100000:
    risk = "Medium"
else:
    risk = "Low"

print(f"Salary: ₹{salary} → Risk Category: {risk}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### 1.3 Loops (For & While)

# COMMAND ----------

# Using a for loop
for i in range(5):
    print(f"Processing record {i}")

# Using a while loop
count = 0
while count < 3:
    print(f"Batch {count} processing")
    count += 1

# COMMAND ----------

salaries = [40000, 52000, 61000, -1, 72000]  # -1 is a bad data value

for s in salaries:
    if s < 0:
        print("Anomaly detected! Salary cannot be negative.")
        break
    print(f"Valid salary: ₹{s}")

# COMMAND ----------

values = [10, 20, 0, 40]

for val in values:
    if val == 0:
        continue
    print(f"100 / {val} = {100 / val}")

# COMMAND ----------

purchase_amount = 12000
is_loyal = True

if purchase_amount > 10000 and is_loyal:
    print("Mark as VIP")
else:
    print("Regular customer")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Input and Output

# COMMAND ----------

city = input("Enter your city: ")
print("You live in", city)

# COMMAND ----------

# MAGIC %md
# MAGIC ## String Concatenation

# COMMAND ----------

name = 'John'
age = 30
salary = 75000.50
print("Hello " + name + ", welcome to the world of Data Engineering.")

# COMMAND ----------

print(f"My name is {name}. I am {age} years old and earn ₹{salary}.")

# COMMAND ----------

# MAGIC %md
# MAGIC ##Arithmatic Operations

# COMMAND ----------

a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus (Remainder):", a % b)
print("Exponent (Power):", a ** b)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Comparison Operator - Functions

# COMMAND ----------

print(a > b)   # True
print(a == 10) # True
print(a != b)  # True
print(a <= 10) # True

# COMMAND ----------

def clean_name(name):
    name = name.strip()         # Remove leading/trailing spaces
    name = name.title()         # Capitalize each word
    return name

raw_name = "   jOHn doE   "
cleaned = clean_name(raw_name)
print(f"Original: '{raw_name}' → Cleaned: '{cleaned}'")

# COMMAND ----------

#Default parameter of function
def apply_tax(price, rate=0.18):
    taxed = price + (price * rate)
    return round(taxed, 2)

print(apply_tax(100))        # Uses default 18% tax
print(apply_tax(100, 0.25))  # Uses custom 25% tax

# COMMAND ----------

# MAGIC %md
# MAGIC ## Lambda and Map

# COMMAND ----------

names = [" alice ", "BOB", "   eve "]

cleaned_names = list(map(lambda x: x.strip().title(), names))
print(cleaned_names)

# COMMAND ----------

# MAGIC %md
# MAGIC ##Filter with Lambda to remove invalid records

# COMMAND ----------

transactions = [120, 0, -10, 450, 300, -5]

valid_transactions = list(filter(lambda x: x > 0, transactions))
print(valid_transactions)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Try Accept

# COMMAND ----------

try:
    age = int(input("Enter your age: "))
    if age < 0:
        raise ValueError("Age cannot be negative")
    print(f"Your age is {age}")
except ValueError as e:
    print(f"Invalid input: {e}")

# COMMAND ----------

# MAGIC %md
# MAGIC ##  Reduce for Aggregate

# COMMAND ----------

from functools import reduce

amounts = [100, 200, 300]
total = reduce(lambda x, y: x + y, amounts)
print(f"Total Amount: ₹{total}")

# COMMAND ----------

# MAGIC %md
# MAGIC ### 1.4 Functions for Code Reusability

# COMMAND ----------

def greet_employee(name):
    return f"Hello, {name}! Welcome to the Data Engineering team."

print(greet_employee("Alice"))
print(greet_employee("Bob"))

# COMMAND ----------

# MAGIC %md
# MAGIC ### 2.1 Working with Lists

# COMMAND ----------

# Creating and modifying a list
employees = ["Alice", "Bob", "Charlie"]
employees.append("David")  # Adding an element
print(employees)

# Accessing elements
print("employee 01")
print(employees[1])  # Bob

# Iterating over a list
print("employee list")
for employee in employees:
    print(employee)

# COMMAND ----------

product_prices = [99.99, 149.99, 199.99, 249.99]

print(product_prices[0])      # Access first element
print(len(product_prices))    # Count of items
product_prices.append(299.99) # Add item
print(product_prices)

# COMMAND ----------

customer = ("Alice", 1989, "Premium")

print(customer[0])      # Access by index
# customer[1] = 1990    #  This will raise an error

# COMMAND ----------

# MAGIC %md
# MAGIC ## Using order with sets

# COMMAND ----------

categories = ["electronics", "fashion", "fashion", "books", "books"]
unique_categories = set(categories)

print(unique_categories)
print("fashion" in unique_categories)

# COMMAND ----------

user_profiles = {
    "u101": "Alice",
    "u102": "Bob",
    "u103": "Charlie"
}

#\\\\\\print(user_profiles["u102"])
user_profiles["u104"] = "David"   # Add a new key-value pair
print(user_profiles)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 2.2 Using Arrays for Numerical Data

# COMMAND ----------

import array

# Creating an array of integers
nums = array.array("i", [1, 2, 3, 4, 5])
nums.append(6)  # Adding an element

print(nums)  # Output: array('i', [1, 2, 3, 4, 5, 6])

# COMMAND ----------

# MAGIC %md
# MAGIC ### 2.3 Using NumPy for Large Data Processing

# COMMAND ----------

import numpy as np

# Creating a NumPy array
np_array = np.array([1, 2, 3, 4, 5])
print(np_array * 2)  # Element-wise operation

# COMMAND ----------

# MAGIC %md
# MAGIC ### 3. Using Generators for Memory Efficiency
# MAGIC        - Generators allow iteration over large datasets without loading everything into memory.

# COMMAND ----------

def large_data_generator():
    for i in range(1, 1000000):
        yield i * 2  # Generate numbers without storing them all in memory

# Accessing generator values
gen = large_data_generator()
print(next(gen))  # First value
print(next(gen))  # Second value

# COMMAND ----------

# MAGIC %md
# MAGIC ### 4. Working with Files and Data Formats

# COMMAND ----------

import pandas as pd
# Read CSV file
df = pd.read_csv("/Volumes/thebricklearning/aianalyticsengineer/datasets/csvsamples/sample_customer_data.csv")

display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Filtering & Transforming Data

# COMMAND ----------

df_filtered = df[df["state"] == "WI"]
display(df_filtered)

df_filtered["additional_pin"] = df_filtered["zip_code"]*2
display(df_filtered)

# COMMAND ----------

# MAGIC %md
# MAGIC Handling Large Datasets Efficiently
# MAGIC For big data, Pandas alone isn’t enough. We use libraries like Dask and PySpark.

# COMMAND ----------

df = spark.read.option("Header","true").csv("/Volumes/thebricklearning/aianalyticsengineer/datasets/csvsamples/sample_customer_data.csv")  # Reads large CSV file efficiently
result = df.groupby("city").count()  # Perform computation

display(result)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Writing Modular Reusable Code

# COMMAND ----------

def extract_data(file_path):
    return spark.read.option("Header","true").csv(file_path)

def transform_data(df):
    df.groupby("city").count()
    return df

def load_data(df, output_path):
    df.to_csv(output_path, index=False)

# ETL Pipeline Execution
df = extract_data("/Volumes/thebricklearning/aianalyticsengineer/datasets/csvsamples/sample_customer_data.csv")
df = transform_data(df)
display(df)

# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC ## Creating a Pandas Series and DataFrame
# MAGIC

# COMMAND ----------

import pandas as pd

# Creating a Series
sales = pd.Series([100, 150, 200, 130])
print("Series:\n", sales)

# Creating a DataFrame
data = {
    "product": ["TV", "AC", "Fan", "Heater"],
    "price": [30000, 25000, 1500, 3500],
    "units": [5, 3, 10, 2]
}

df = pd.DataFrame(data)
print("\nDataFrame:\n", df)

# COMMAND ----------

print(df["product"])         # Access column
print(df[0:2])               # Slice first two rows
print(df.loc[1])             # Access row by index label
print(df.iloc[2])            # Access row by position

# COMMAND ----------

print(df.head())                 # First 5 rows
print(df.describe())            # Summary statistics
print(df["revenue"].mean())     # Average revenue

# COMMAND ----------

# MAGIC %md
# MAGIC #  Creating a PySpark DataFrame

# COMMAND ----------

df_spark = spark.read.option("Header","true").csv("/Volumes/thebricklearning/aianalyticsengineer/datasets/csvsamples/sample_customer_data.csv")
df_spark.select("name", "email").show()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Filter in Spark

# COMMAND ----------

df_spark.filter("state = 'WI'").show()


# COMMAND ----------

# MAGIC %md
# MAGIC ## Add columns in spark

# COMMAND ----------

from pyspark.sql.functions import col, split

# Create a new column
updated_df = df_spark.withColumn("name", split(col("name"), " ")[0])
display(updated_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Small Exercise
# MAGIC
# MAGIC 1. Read CSV from volume 
# MAGIC 2. Clean, Filter and Add columns
# MAGIC 3. Save the Data
