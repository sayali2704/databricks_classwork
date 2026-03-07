# Databricks notebook source
# MAGIC %md
# MAGIC # Data from the real world is messy - and most of that mess is in text.
# MAGIC
# MAGIC  Think about examples you'll face every day:
# MAGIC - Removing unwanted characters from customer names
# MAGIC - Validating email or phone formats
# MAGIC - Extracting numbers or dates from log strings
# MAGIC - Detecting IDs like INV-1234 or TXN_2025_01
# MAGIC
# MAGIC Regex (Regular Expressions) lets you describe a text pattern and find or fix those patterns instantly - like a text search engine for your data.

# COMMAND ----------

# MAGIC %md
# MAGIC ### What Is Regex?
# MAGIC
# MAGIC Regex stands for Regular Expression - a mini language for describing search patterns in text.
# MAGIC You use it through Python's built-in re module.
# MAGIC
# MAGIC - re.findall()
# MAGIC - re.match()
# MAGIC - re.sub()
# MAGIC - re.split()

# COMMAND ----------

import re

# COMMAND ----------

# MAGIC %md
# MAGIC ### 1. Basic Regex Functions

# COMMAND ----------

import re

text = "Data engineers love data and big data platforms."
matches = re.findall("data", text, flags=re.IGNORECASE)
print(matches)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 2. Meta Characters - The Building Blocks
# MAGIC
# MAGIC Regex uses special symbols to define patterns.

# COMMAND ----------

# MAGIC %md
# MAGIC ![](/Volumes/thedataengineering_00/data/sampledata/sampleimages/regex.png)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 3. Extracting Numbers from Text

# COMMAND ----------

import re
text = "Order ID: 4532, Amount: 679089 USD"
numbers = re.findall(r'\d+', text)
print(numbers)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 4. Validating Email Addresses

# COMMAND ----------

import re

emails = ["user@example.com", "info@data", "test@domain.co.in"]

pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

for e in emails:
    if re.match(pattern, e):
        print(" Valid:", e)
    else:
        print(" Invalid:", e)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 5. Extracting Dates from Log Messages

# COMMAND ----------

log = "2025-10-08 Process started at 09:00; 2025-10-08 completed."
dates = re.findall(r'\d{4}-\d{2}-\d{2}', log)
print(dates)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 6. Cleaning Special Characters from Text

# COMMAND ----------

text = "Hello@@ World##!! Data-Engineering$$ Rocks"
cleaned = re.sub(r'[^A-Za-z0-9 ]+', '', text)
print(cleaned)

# COMMAND ----------

# MAGIC %md
# MAGIC You just removed everything except alphabets, numbers, and spaces - a typical step before writing clean data downstream.

# COMMAND ----------

# MAGIC %md
# MAGIC ### 7. Masking Sensitive Information (PII Example)
# MAGIC Let's hide customer emails before saving logs

# COMMAND ----------

data = "Customer email address: john.doe@example.com"
masked = re.sub(r'[\w\.-]+@[\w\.-]+\.\w+', '[EMAIL MASKED]', data)
print(masked)

# COMMAND ----------

# MAGIC %md
# MAGIC Regex is powerful for data governance and PII masking in audit pipelines.

# COMMAND ----------

# MAGIC %md
# MAGIC ### 8. Split Strings with Multiple Delimiters
# MAGIC
# MAGIC Instead of just split(','), regex can handle multiple separators.

# COMMAND ----------

text = "data,engineering;python|spark"
parts = re.split(r'[;,|]', text)
print(parts)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 9. Real-World Scenario - Validate Customer Records

# COMMAND ----------

records = [
    {"email": "john@info.com", "phone": "9876543210"},
    {"email": "akash@", "phone": "9988"},
    {"email": "priya@data.org", "phone": "9876543212"},
]

email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
phone_pattern = r'^\d{10}$'

for r in records:
    valid_email = bool(re.match(email_pattern, r["email"]))
    valid_phone = bool(re.match(phone_pattern, r["phone"]))

    if valid_email and valid_phone:
        print(" Valid record:", r)
    else:
        print(" Invalid record:", r)

# COMMAND ----------

# MAGIC %md
# MAGIC # Summary
# MAGIC
# MAGIC Regex is the Swiss Army Knife of text cleaning - once you master it, you'll clean any dataset quickly and confidently.

# COMMAND ----------

# MAGIC %md
# MAGIC Practice Tasks for Students
# MAGIC
# MAGIC - Extract all numbers from: "Order#1001 total=250.50 USD, Order#1002 total=450.75 USD"
# MAGIC - Find all words starting with a capital letter in "Data Engineers Build Reliable Pipelines"
# MAGIC - Validate phone numbers of 10 digits only.
# MAGIC - Remove all non-alphanumeric characters from "Hello!!! Data@2025"
# MAGIC - Mask all email IDs in a paragraph with [MASKED].
