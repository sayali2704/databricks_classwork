# Databricks notebook source
# MAGIC %md
# MAGIC # Day 12: pandas Part 1 - Series, DataFrames, Reading & Writing Data

# COMMAND ----------

# MAGIC %md
# MAGIC In real pipelines, once data lands from databases or files, you often need to:
# MAGIC
# MAGIC - Clean, filter, and transform it
# MAGIC - Join with reference tables
# MAGIC - Aggregate before writing to your warehouse
# MAGIC
# MAGIC That's where pandas shines.
# MAGIC It's like having a mini in-memory SQL engine, perfect for exploring and shaping data before pushing to Spark, Databricks, or any downstream system.

# COMMAND ----------

# MAGIC %md
# MAGIC ### What Is pandas?
# MAGIC
# MAGIC Pandas is a Python library for working with structured data - rows and columns - just like Excel or SQL tables.
# MAGIC
# MAGIC - Series → one-dimensional data (like a single column)
# MAGIC - DataFrame → two-dimensional data (rows + columns)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Creating Series - The Building Block
# MAGIC
# MAGIC A Series represents one column of data.

# COMMAND ----------

import pandas as pd

# Example 1: from list
s = pd.Series([100, 200, 300, 400,500], name="Salary")
print(s)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Creating a DataFrame from Dictionary
# MAGIC
# MAGIC A DataFrame is made up of multiple Series (columns) combined.

# COMMAND ----------

data = { 
        "emp_id":[1,2,3,4],
        "emp_name":["John","Mary","Mike","Mary2"],
        "salary":[10000,20000,30000, 50000]
        }

employees_df = pd.DataFrame(data)
print(employees_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Reading csv using a pandas

# COMMAND ----------

employees_df = pd.read_csv('/Volumes/thedataengineering_00/data/sampledata/sampleimages/employee_panda.csv')
print(employees_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Inspecting the Data

# COMMAND ----------

print(employees_df.head())        # First 5 rows
print(employees_df.tail())        # Last 5 rows
print(employees_df.shape)         # (rows, columns)
print(employees_df.columns)       # Column names
print(employees_df.dtypes)        # Data types
print(employees_df.info())        # Summary info

# COMMAND ----------

# MAGIC %md
# MAGIC ### selecting one column

# COMMAND ----------

employees_df["emp_name"]

# COMMAND ----------

# MAGIC %md
# MAGIC ### selecting multiple column

# COMMAND ----------

employees_df[["emp_name","salary"]]

# COMMAND ----------

# MAGIC %md
# MAGIC ### Filtering with conditions:

# COMMAND ----------

high_salary = employees_df[employees_df["salary"] > 20000]
print(high_salary)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Real-World Mini Exercise
# MAGIC Let's simulate a full pipeline with the sample tables:

# COMMAND ----------

import pandas as pd

# Step 1: Read
employees_df = pd.read_csv("/Volumes/thedataengineering_00/data/sampledata/sampleimages/employee_panda.csv")
department_df = pd.read_csv("/Volumes/thedataengineering_00/data/sampledata/sampleimages/department_panda.csv")

# Step 2: Clean
employees_df["emp_name"] = employees_df["emp_name"].str.strip().str.title()

# Step 3: Join
final_df = employees_df.merge(department_df, on="department_id", how="left")

# Step 4: Write
final_df.to_csv("employee_department_clean.csv", index=False)

print(" Employee-Department table created successfully!")

# COMMAND ----------

print(final_df)

# COMMAND ----------

# MAGIC %md
# MAGIC Practice Tasks
# MAGIC
# MAGIC - Create a Series of salaries and find its average.
# MAGIC -  Load employees.csv and print only names and salaries.
# MAGIC -  Filter employees with salary > 10,000.
# MAGIC -  Join employees with departments and save to a new file.
# MAGIC -  Load back the new CSV and verify record count.
