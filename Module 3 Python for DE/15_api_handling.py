# Databricks notebook source
# MAGIC %md
# MAGIC ## Working with APIs - GET/POST Requests and Parsing Responses

# COMMAND ----------

# MAGIC %md
# MAGIC Modern data pipelines don't just read files - they often ingest data from real-time services, partner systems, or public APIs.
# MAGIC
# MAGIC For example:
# MAGIC
# MAGIC - Get daily weather or currency exchange data
# MAGIC - Fetch product or customer info from CRM APIs
# MAGIC - Ingest logs or alerts from observability APIs
# MAGIC
# MAGIC So, understanding how to use Python's requests module to interact with APIs is a key skill in building ingestion pipelines.

# COMMAND ----------

# MAGIC %md
# MAGIC ### What Is an API?
# MAGIC
# MAGIC An API (Application Programming Interface) is how two systems talk to each other.
# MAGIC  It's like saying: "Give me your data in JSON, I'll process it."
# MAGIC  
# MAGIC Most data APIs use:
# MAGIC
# MAGIC HTTP Methods:
# MAGIC
# MAGIC - GET → Fetch data
# MAGIC - POST → Send data or upload something
# MAGIC
# MAGIC JSON format for responses
# MAGIC Endpoints (URLs) to access specific data

# COMMAND ----------

# MAGIC %md
# MAGIC ### 2. Setup - Import the requests Library

# COMMAND ----------

import requests

# COMMAND ----------

# MAGIC %md
# MAGIC ### 3. Example 1: Simple GET Request (JSONPlaceholder API)
# MAGIC A dummy API that returns fake JSON data - perfect for practice.

# COMMAND ----------

import requests

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)

print(response.status_code)   # Check if successful (200)
print(response.json()[0])     # Print first record

# COMMAND ----------

# MAGIC %md
# MAGIC ### 4. Parse and Load API Data into pandas

# COMMAND ----------

import pandas as pd

users = response.json()
df = pd.DataFrame(users)
print(df)
print(df[["id", "name", "email", "address"]].head())

# COMMAND ----------

# MAGIC %md
# MAGIC ### Flatten Nested JSON

# COMMAND ----------

df["city"] = df["address"].apply(lambda x: x["city"])
df_with_city = df[["id", "name", "email", "city"]]
print(df_with_city.head())

# COMMAND ----------

# MAGIC %md
# MAGIC ### 5. Example 2: Calling Weather API (Open-Meteo)

# COMMAND ----------

url = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 19.07, "longitude": 72.87, "current_weather": True}

response = requests.get(url, params=params)
data = response.json()
print(data["current_weather"])

# COMMAND ----------

weather_df = pd.DataFrame([data["current_weather"]])
print(weather_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ###  6. Example 3: POST Request (Sending Data)
# MAGIC
# MAGIC POST is used to send data to an API - for example, creating a new record.

# COMMAND ----------

url = "https://jsonplaceholder.typicode.com/posts"
payload = {
    "title": "Data Engineering Rocks!",
    "body": "Learning API handling with Python",
    "userId": 1
}

response = requests.post(url, json=payload)
print(response.status_code)
print(response.json())

# COMMAND ----------

# MAGIC %md
# MAGIC ###  7. Error Handling (Always a Must in ETL)

# COMMAND ----------

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()   # Raises exception for 4xx/5xx
    data = response.json()
except requests.exceptions.Timeout:
    print(" Timeout - API took too long to respond.")
except requests.exceptions.HTTPError as err:
    print(" HTTP Error:", err)
except Exception as e:
    print(" Unexpected Error:", e)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 8. Real-World Mini Project - Ingest Data from API → pandas → CSV

# COMMAND ----------

import requests, pandas as pd

# Step 1: Extract
url = "https://jsonplaceholder.typicode.com/comments"
response = requests.get(url)
data = response.json()

# Step 2: Transform
comments_df = pd.DataFrame(data)
comments_df = comments_df[["postId", "id", "name", "email", "body"]]

# Step 3: Load
comments_df.to_csv("/Volumes/thedataengineering_00/data/sampledata/comments_data.csv", index=False)

print(" Fetched", len(comments_df), "records from API and saved to comments_data.csv")
