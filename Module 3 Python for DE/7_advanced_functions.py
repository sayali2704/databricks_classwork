# Databricks notebook source
# MAGIC %md
# MAGIC
# MAGIC #  Advanced Functions: Lambda, Map, Filter, and Modular Programming

# COMMAND ----------

# MAGIC %md
# MAGIC In real-world pipelines, you often apply small transformations repeatedly - clean text, calculate ratios, validate fields, or filter rows.
# MAGIC
# MAGIC Instead of writing long loops, Python offers functional shortcuts:
# MAGIC
# MAGIC - lambda → write small, anonymous functions
# MAGIC - map() → apply a function to every element
# MAGIC - filter() → keep only elements that meet a condition
# MAGIC
# MAGIC These are the hidden workhorses in many pandas, PySpark, and ETL transformations.

# COMMAND ----------

# MAGIC %md
# MAGIC # What Is a Lambda Function?
# MAGIC
# MAGIC A lambda function is a one-line, anonymous function.
# MAGIC  It's used when you don't want to formally define a full function with def.
# MAGIC
# MAGIC
# MAGIC           lambda arguments: expression

# COMMAND ----------

square = lambda x: x*x

print(square(6))

# COMMAND ----------

# MAGIC %md
# MAGIC ##  B. map() - Apply Function to Every Element
# MAGIC map(function, iterable) → applies a function to each item and returns an iterator.

# COMMAND ----------

#Apply discounts to all the sales values

sales = [1000,30000,5000,8000]

discount = lambda x: x*0.8

final = list(map(discount,sales))
print(final)

# COMMAND ----------

# MAGIC %md
# MAGIC ### C. filter() - Select Items Based on a Condition
# MAGIC
# MAGIC filter(function, iterable) → returns only items where the function returns True.

# COMMAND ----------

discounted_price = list(filter(lambda x:x*0.8,sales))
print(discounted_price)

# COMMAND ----------

# MAGIC %md
# MAGIC # Combining map() and filter()
# MAGIC
# MAGIC You can combine both for transformations + filtering.

# COMMAND ----------

sales = [12000, 8000, 15000, 6000]

# Step 1: Keep high sales
filtered = filter(lambda x: x > 10000, sales)

# Step 2: Apply a 10% discount
discounted = map(lambda x: x * 0.9, filtered)

print(list(discounted))

# COMMAND ----------

# MAGIC %md
# MAGIC # E. reduce() for Aggregation
# MAGIC
# MAGIC If you need to aggregate all elements into a single result, use reduce() from functools.

# COMMAND ----------

from functools import reduce

sales = [100, 200, 300, 400]
total = reduce(lambda x, y: x * y, sales)
print("Total Sales:", total)

# COMMAND ----------

# MAGIC %md
# MAGIC ###  DE Pipeline Example 1: Clean and Validate Data

# COMMAND ----------

customers = [" akash ", "  Priya", "Rohan  ", ""]

# Step 1: Strip extra spaces
cleaned = list(map(lambda x: x.strip(), customers))

# Step 2: Filter out empty names
valid_customers = list(filter(lambda x: x != "", cleaned))

print(valid_customers)

# COMMAND ----------

# MAGIC %md
# MAGIC ###  DE Pipeline Example 2: Clean and Validate Data

# COMMAND ----------

sales = [8000, 15000, 9500, 12000]

status = list(map(lambda x: "High" if x > 10000 else "Low", sales))
print(status)

# COMMAND ----------

#Extract
def read_sales_data():
    return [12000, 8000, 15000, 6000]

#transform.py
def filter_high_sales(sales):
    return list(filter(lambda x: x > 10000, sales))


#load
def load_to_db(data):
    print(f"Loaded {len(data)} records to database.")



# COMMAND ----------



data = read_sales_data()
filtered = filter_high_sales(data)
load_to_db(filtered)

# COMMAND ----------

# MAGIC %md
# MAGIC Practice Tasks
# MAGIC
# MAGIC - Write a lambda that converts Fahrenheit → Celsius.
# MAGIC - Use map() to add 5% tax to all prices.
# MAGIC - Use filter() to keep only positive numbers from a list.
# MAGIC - Combine map and filter to clean and transform names.
# MAGIC - Try splitting your logic into multiple .py files and run from main.py.

# COMMAND ----------

# MAGIC %md
# MAGIC # Summary
# MAGIC
# MAGIC Functional programming helps data engineers write shorter, cleaner, and faster transformation logic. When combined with modular design, it lays the foundation for scalable ETL jobs that are easy to maintain and debug.
