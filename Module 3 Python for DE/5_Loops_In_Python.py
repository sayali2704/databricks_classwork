# Databricks notebook source
# MAGIC %md
# MAGIC # Loops in Python - for & while

# COMMAND ----------

# MAGIC %md
# MAGIC In data engineering, we process thousands - or millions - of records every day. 
# MAGIC
# MAGIC When you:
# MAGIC
# MAGIC - Read each row from a CSV,
# MAGIC - Validate a list of file names,
# MAGIC - Or calculate totals from multiple data entries,
# MAGIC
# MAGIC you're using loops behind the scenes.
# MAGIC Loops are how you iterate - move through a dataset, one element at a time - and apply logic.

# COMMAND ----------

# MAGIC %md
# MAGIC # What Is a Loop?
# MAGIC
# MAGIC A loop allows you to repeat a block of code as long as a condition is true, or for every item in a collection.
# MAGIC
# MAGIC Python has two main types of loops:
# MAGIC
# MAGIC - for loop - iterate over items
# MAGIC - while loop - repeat until a condition fails

# COMMAND ----------

# MAGIC %md
# MAGIC ## 1. The for Loop
# MAGIC
# MAGIC The for loop is used when you know what you're looping over - like a list, dictionary, or range of numbers.
# MAGIC
# MAGIC         for variable in sequence:
# MAGIC                  # do something

# COMMAND ----------

regions = ["US", "EU", "APAC"]

for r in regions:
    print("Processing region:", r)

# COMMAND ----------

for i in range(1,10):
  print(i)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Example: Looping Through a Dataset

# COMMAND ----------

sales = [12000, 8000, 15000, 6000]

for amount in sales:
    if amount > 10000:
        print("High sale:", amount)
    else:
        print("Normal sale:", amount)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Looping Through Dictionaries

# COMMAND ----------

record = {"region": "US", "revenue": 12000, "cost": 8000}

for key, value in record.items():
    print(key, "→", value)

# COMMAND ----------

# MAGIC %md
# MAGIC # 2. The while Loop
# MAGIC
# MAGIC Used when you don't know in advance how many times to loop - you keep looping while a condition is true.
# MAGIC
# MAGIC     while condition
# MAGIC         #do something
# MAGIC

# COMMAND ----------

count = 1
while count <= 5:
    print("Processing batch:", count)
    count += 1

# COMMAND ----------

# MAGIC %md
# MAGIC # Using break and continue
# MAGIC
# MAGIC These control how loops behave: break → Stop the loop completely

# COMMAND ----------

# MAGIC %md
# MAGIC continue → Skip current iteration, go to next

# COMMAND ----------

for num in range(1, 6):
    if num == 3:
        continue
    print(num)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Data Validation Loop

# COMMAND ----------

files = ["sales_jan.csv", "sales_feb.csv", "temp.txt", "sales_mar.csv"]

for f in files:
    if not f.endswith(".csv"):
        print(f, "→ Skipped (Invalid format)")
        continue
    print(f, "→ Ready for ingestion") -> Ingest_File()

# COMMAND ----------

# MAGIC %md
# MAGIC ## Nested Loops

# COMMAND ----------

datasets = {
    "US": [12000, 15000],
    "EU": [8000, 7000]
}

for region, sales in datasets.items():
    for s in sales:
        print(region, "→", s)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Loop + Condition - A Classic Data Engineering Pattern

# COMMAND ----------

records = [
    {"id": 1, "amount": 12000},
    {"id": 2, "amount": 8000},
    {"id": 3, "amount": 5000},
]

for r in records:
    if r["amount"] > 10000:
        print(" Valid:", r)
    else:
        print(" Skipped:", r)

# COMMAND ----------

# MAGIC %md
# MAGIC Mini Practice Tasks (for Students)
# MAGIC
# MAGIC - Print numbers from 1 to 10 using a for loop.
# MAGIC - Print only even numbers between 1 and 20.
# MAGIC - Given a list of sales, print "High" if >10000 else "Low".
# MAGIC - Given a list of filenames, print only .csv ones.
# MAGIC - Count how many numbers in a list are greater than 500.

# COMMAND ----------

# MAGIC %md
# MAGIC # Summary
# MAGIC
# MAGIC Loops are the heartbeat of data processing. They help automate repetitive actions - reading files, validating data, aggregating results - and prepare you for working with libraries like pandas or SQL connections.
