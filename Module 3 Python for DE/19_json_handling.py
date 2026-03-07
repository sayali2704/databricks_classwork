# Databricks notebook source
# MAGIC %md
# MAGIC # Reading, Parsing, and Flattening Nested JSON

# COMMAND ----------

# MAGIC %md
# MAGIC In real-world data pipelines, JSON is everywhere:
# MAGIC
# MAGIC - APIs (weather, CRM, logs, social media)
# MAGIC - NoSQL exports (MongoDB, Firestore)
# MAGIC - Nested data from streaming or CDC feeds
# MAGIC
# MAGIC JSON gives flexibility but makes processing harder.
# MAGIC As a data engineer, you must know how to flatten nested fields so they fit into tabular formats (SQL tables, DataFrames, Parquet, Delta).

# COMMAND ----------

# MAGIC %md
# MAGIC ### 1. What Is JSON?
# MAGIC
# MAGIC JSON (JavaScript Object Notation) is a text format for structured data.
# MAGIC  It represents data as key–value pairs, lists, and nested objects.

# COMMAND ----------

{
  "id": 1,
  "name": "John",
  "address": {
    "city": "Mumbai",
    "zip": "400001"
  },
  "skills": ["Python", "SQL", "Databricks"]
}

# COMMAND ----------

# MAGIC %md
# MAGIC Nested objects (address) and arrays (skills) are common - and must be flattened for analytics.

# COMMAND ----------

# MAGIC %md
# MAGIC ## 2. Reading JSON Files in Python

# COMMAND ----------

import json

with open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/employees_json1.json", "r") as f:
    data = json.load(f)

print(data)

# COMMAND ----------

# MAGIC %md
# MAGIC b) Using pandas directly:

# COMMAND ----------

import pandas as pd

# Read the JSON file
df = pd.read_json(
    "/Volumes/thedataengineering_00/data/sampledata/sampleimages/employees_json1.json",
    typ="series"
)

# Convert Series → DataFrame
df = df.to_frame().T

print(df)


# COMMAND ----------

# MAGIC %md
# MAGIC ## 3. Flattening Nested JSON - Single-Level Nesting
# MAGIC We can flatten address.city and address.zip into columns.

# COMMAND ----------

import pandas as pd
from pandas import json_normalize

data = {
  "id": 1,
  "name": "Akash",
  "address": {"city": "Mumbai", "zip": "400001"},
  "skills": ["Python", "SQL", "Databricks"]
}

df = json_normalize(data)
print(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ## 4. Flattening Nested Lists (One-to-Many Relationships)

# COMMAND ----------

data = [
  {
    "id": 1,
    "name": "Akash",
    "skills": ["Python", "SQL", "Databricks"]
  },
  {
    "id": 2,
    "name": "Priya",
    "skills": ["Excel", "PowerBI"]
  }
]

# COMMAND ----------

df = pd.json_normalize(data)
print(df)

# COMMAND ----------

df_exploded = df.explode("skills")
print(df_exploded)

# COMMAND ----------

response = {
  "company": "Infocepts",
  "location": "Mumbai",
  "departments": [
    {
      "dept_id": 10,
      "dept_name": "Sales",
      "employees": [
        {"emp_id": 1, "name": "John", "salary": 12000},
        {"emp_id": 2, "name": "Neha", "salary": 11000}
      ]
    },
    {
      "dept_id": 20,
      "dept_name": "IT",
      "employees": [
        {"emp_id": 3, "name": "Rohan", "salary": 15000}
      ]
    }
  ]
}

dept_df = pd.json_normalize(response, record_path=["departments"])
print(dept_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 6. Flattening and Writing to Files
# MAGIC Once flattened, write data for downstream use:

# COMMAND ----------

dept_df.to_csv("/Volumes/thedataengineering_00/data/sampledata/sampleimages/department_flat.csv", index=False)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 7. Parsing JSON from API Directly
# MAGIC You can combine this with your Day 18 learning.

# COMMAND ----------

import requests, pandas as pd

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
data = response.json()

# Flatten nested address and company details
df = pd.json_normalize(data)
print(df.columns)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 8. Handling Large JSON Files (Performance Tip)
# MAGIC For huge JSON files (hundreds of MBs), read in chunks:

# COMMAND ----------

data_iter = pd.read_json("large_data.json", lines=True, chunksize=10000)
for chunk in data_iter:
    process_chunk(chunk)

# COMMAND ----------

# MAGIC %md
# MAGIC # Summary
# MAGIC
# MAGIC You've now mastered the art of converting complex JSON → tabular data - a vital step in any ingestion pipeline.

# COMMAND ----------

# MAGIC %md
# MAGIC Practice Tasks
# MAGIC
# MAGIC - Read a JSON file with nested address and flatten into columns.
# MAGIC -  Use .explode() to expand skills for each employee.
# MAGIC -  Flatten the "departments → employees" JSON structure into one table.
# MAGIC -  Fetch API data (from https://jsonplaceholder.typicode.com/users) and flatten it.
# MAGIC -  Save the final flattened table into a CSV for analysis.
