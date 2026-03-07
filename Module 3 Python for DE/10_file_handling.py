# Databricks notebook source
# MAGIC %md
# MAGIC # File Handling Part 1 - Reading & Writing Text and CSV Files

# COMMAND ----------

# MAGIC %md
# MAGIC Every data pipeline starts and ends with files - logs, CSVs, JSONs, or flat files. You'll read from a raw source, clean or transform it, and write it back.
# MAGIC
# MAGIC As a data engineer, you'll often:
# MAGIC - Read raw CSVs from ingestion folders
# MAGIC - Write cleaned datasets to processed zones
# MAGIC - Log pipeline events into text files
# MAGIC
# MAGIC Today we'll master text & CSV file operations - safely and efficiently.

# COMMAND ----------

# MAGIC %md
# MAGIC ###  1. Opening and Closing Files

# COMMAND ----------

# MAGIC %md
# MAGIC ###Why we use Databricks Volumes for practicals?

# COMMAND ----------

file = open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/sample.txt", "r")  # 'r' = read mode
content = file.read()
print(content)
file.close()

# COMMAND ----------

# MAGIC %md
# MAGIC ### 2. Using with open() - The Safe Way
# MAGIC This automatically closes the file, even if an error occurs.

# COMMAND ----------

with open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/sample.txt", "r") as f:
    data = f.read()
    print(data)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 3. Reading Files Line by Line
# MAGIC Sometimes you want to process each record individually.

# COMMAND ----------

with open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/sample.txt", "r") as f:
    for line in f:
        print(line.strip() + "   awesome")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Opportunity to apply conditions

# COMMAND ----------

with open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/sample.txt", "r") as f:
    for line in f:
        if line.startswith("Hello"):
            print(line.strip() + "   awesome")

# COMMAND ----------

# MAGIC %md
# MAGIC ### 4. Writing to a File
# MAGIC Use 'w' (write) or 'a' (append) modes.

# COMMAND ----------

with open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/log.txt", "w") as f:
    f.write("Data ingestion started.\n")
    f.write("File validated successfully.\n")

# COMMAND ----------

with open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/log.txt", "r") as f:
    for line in f:
        print(line.strip())

# COMMAND ----------

# MAGIC %md
# MAGIC 'w' overwrites existing content, 'a' appends to existing files.

# COMMAND ----------

# MAGIC %md
# MAGIC ### 5. Reading and Writing CSV Files
# MAGIC CSV (Comma-Separated Values) is the bread-and-butter of data exchange.

# COMMAND ----------

import csv

header = ["id", "name", "amount"]
rows = [
    [1, "Akash", 12000],
    [2, "Priya", 8000],
    [3, "Rohan", 15000],
    [4, "Neha", 18000],
    [5, "Raj", 9500]
]
with open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/python_sales.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(rows)

# COMMAND ----------

import csv

with open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/python_sales.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 6. Using DictReader and DictWriter
# MAGIC Prefer dictionaries for column-name access.

# COMMAND ----------

import csv

with open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/python_sales.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)
        print(row["name"], "→", row["amount"])

# COMMAND ----------

# MAGIC %md
# MAGIC ### Writing as Dictionaries

# COMMAND ----------

data = [
    {"id": 4, "name": "Neha", "amount": 18000},
    {"id": 5, "name": "Raj", "amount": 9500}
]

with open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/python_sales.csv", "a", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "name", "amount"])
    for row in data:
        writer.writerow(row)

# COMMAND ----------

import csv

with open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/python_sales.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["name"], "→", row["amount"])

# COMMAND ----------

# MAGIC %md
# MAGIC ### 7. Handling File Errors Gracefully
# MAGIC Always use try-except around file operations.

# COMMAND ----------

try:
    with open("missing.csv", "r") as f:
        data = f.read()
except FileNotFoundError:
    print(" File not found!")

# COMMAND ----------

# MAGIC %md
# MAGIC ### 8. Mini Data Engineering Scenario
# MAGIC Let's combine everything to read a raw CSV and write a clean version.

# COMMAND ----------

import csv

with open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/python_sales.csv", "r") as infile, open("/Volumes/thedataengineering_00/data/sampledata/sampleimages/clean_sales.csv", "w", newline="") as outfile:
    reader = csv.DictReader(infile)
    writer = csv.DictWriter(outfile, fieldnames=["id", "name", "amount"])
    writer.writeheader()

    for row in reader:
        row["name"] = row["name"].strip().title()
        writer.writerow(row)

print(" Clean file written successfully!")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Practice Tasks
# MAGIC
# MAGIC - Create a text file and append 3 log entries using 'a' mode.
# MAGIC - Write a CSV of 5 employees and read back only names.
# MAGIC - Modify a CSV to capitalize all names.
# MAGIC - Handle file not found errors gracefully.
# MAGIC - Build a mini "raw → clean" CSV transformation script.
