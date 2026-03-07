# Databricks notebook source
# MAGIC %md
# MAGIC # Control Flow in Python - if, elif, else & Conditions

# COMMAND ----------

# MAGIC %md
# MAGIC Why Control Flow Matters in Data Engineering
# MAGIC Every pipeline needs decisions.
# MAGIC
# MAGIC Think of some examples:
# MAGIC
# MAGIC - If a file arrives in the bucket → trigger ingestion
# MAGIC - If revenue > cost → mark profit as "Positive"
# MAGIC - If column is null → replace it with a default value
# MAGIC - If data quality score < 90 → send alert
# MAGIC
# MAGIC All of these come down to control flow - Python's way of letting your code "decide" what to do next.

# COMMAND ----------

# MAGIC %md
# MAGIC # What Is Control Flow?
# MAGIC
# MAGIC ![](/Volumes/thedataengineering_00/data/sampledata/sampleimages/flow_diagram.png)
# MAGIC
# MAGIC Control flow simply means controlling the order in which your code executes, based on certain conditions.
# MAGIC
# MAGIC In Python, we use three main keywords for this:
# MAGIC
# MAGIC -  if
# MAGIC -  elif (else if)
# MAGIC -  else

# COMMAND ----------

revenue = 12000
cost = 8000

if revenue > cost:
    print("Profit achieved!")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Adding else - Two-Way Decision

# COMMAND ----------

revenue = 7000
cost = 9000

if revenue > cost:
    print("Profit achieved!")
else:
    print("Loss recorded!")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Adding elif - Multiple Conditions

# COMMAND ----------

revenue = 100000
cost = 1000000

if revenue > cost:
    print("Profit achieved!")
elif revenue == cost:
    print("Break-even point!")
else:
    print("Loss recorded!")

# COMMAND ----------

# MAGIC %md
# MAGIC ###  Combining Conditions with Logical Operators

# COMMAND ----------

revenue = 15000
cost = 9000
region = "APAC"

if revenue > cost and region == "APAC":
    print("Strong APAC performance!")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Nested if Statements

# COMMAND ----------

country = "India"
sales = 12000

if country == "India":
    if sales > 10000:
        print("Top performer in India!")

# COMMAND ----------

# MAGIC %md
# MAGIC But be careful: deep nesting makes code harder to read. Prefer and/or instead when possible.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Realistic Example: Data Quality Check
# MAGIC
# MAGIC In real data engineering, you'll often perform data validations before loading data.

# COMMAND ----------

record_count = 10000
null_percentage = 3.5

if record_count == 0:
    print("No data received!")
elif null_percentage > 10:
    print("Data quality issue - too many nulls!")
else:
    print("Data looks good to load.")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Example: Categorizing Revenue

# COMMAND ----------

revenue = 45000

if revenue >= 100000:
    print("High Value Customer")
elif revenue >= 50000:
    print("Medium Value Customer")
else:
    print("Low Value Customer")

# COMMAND ----------

# MAGIC %md
# MAGIC # The pass Statement
# MAGIC
# MAGIC Sometimes you want to leave a block empty temporarily - Python allows that with pass.

# COMMAND ----------

if revenue > 10000:
    pass  # Placeholder for logic to be added later

# COMMAND ----------

# MAGIC %md
# MAGIC ### Mini Dataset Example (Connecting to Data)

# COMMAND ----------

sales_data = [
    {"region": "US", "revenue": 12000, "cost": 8000},
    {"region": "EU", "revenue": 6000, "cost": 7000},
    {"region": "APAC", "revenue": 10000, "cost": 10000},
]

for record in sales_data:
    if record["revenue"] > record["cost"]:
        print(record)
        print(record["region"], "→ Profit")
    elif record["revenue"] == record["cost"]:
        print(record)
        print(record["region"], "→ Break-even")
    else:
        print(record)
        print(record["region"], "→ Loss")

# COMMAND ----------

# MAGIC %md
# MAGIC # In Data Engineering Context
# MAGIC
# MAGIC Control flow drives ETL decisions - what to ingest, transform, or alert.
# MAGIC It's also used in data validation, pipeline branching, and conditional transformations.
