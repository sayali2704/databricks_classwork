# Databricks notebook source
# MAGIC %md
# MAGIC # Date & Time Handling - datetime, Formatting, and Timezones

# COMMAND ----------

# MAGIC %md
# MAGIC Every data engineer eventually deals with timestamps - when a transaction happened, when a job ran, or how old a record is.
# MAGIC
# MAGIC - Poor handling of timezones or formats leads to:
# MAGIC - Wrong aggregations ("sales by day" off by a few hours)
# MAGIC - Wrong freshness calculations
# MAGIC - Duplicates or missed events
# MAGIC
# MAGIC That's why mastering the Python datetime module - and pandas' time utilities - is essential for reliable pipelines.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Importing Datetime libraries

# COMMAND ----------

from datetime import datetime, date, timedelta
import pandas as pd
import pytz  # for timezone handling

# COMMAND ----------

today = date.today()
now = datetime.now()

print("Today's Date:", today)
print("Current DateTime:", now)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Creating Specific Dates and Times

# COMMAND ----------

custom_date = datetime(2025, 5, 10, 14, 30, 0)
print(custom_date)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Formatting Dates (String ↔ Datetime)
# MAGIC
# MAGIC Real-world data often stores dates as strings.
# MAGIC  We must convert and format them properly.

# COMMAND ----------

date_str = "2025-10-07 21:30:00"
dt_obj = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")

print(dt_obj)
print(dt_obj.strftime("%d-%b-%Y %I:%M %p"))

# COMMAND ----------

# MAGIC %md
# MAGIC ###  Date Arithmetic with timedelta
# MAGIC To compute differences or add/subtract days:

# COMMAND ----------

yesterday = date.today() - timedelta(days=1)
future_date = datetime.now() + timedelta(weeks=2)

print("Yesterday:", yesterday)
print("Two weeks later:", future_date)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Difference Between Two Dates

# COMMAND ----------

start = datetime(2025, 10, 1, 10, 0)
end = datetime(2025, 10, 7, 22, 0)

diff = end - start
print(diff)
print(diff.days, "days")
print(diff.total_seconds() / 3600, "hours")

# COMMAND ----------

# MAGIC %md
# MAGIC ### Handling Timezones (Critical in Global Pipelines)

# COMMAND ----------

# MAGIC %md
# MAGIC ### a) Make a datetime "timezone aware"

# COMMAND ----------

import pytz

utc = pytz.UTC
local_dt = datetime.now(utc)
print("UTC Time:", local_dt)

# COMMAND ----------

# MAGIC %md
# MAGIC Always store timestamps in UTC in your data lake - and convert to local only for display.

# COMMAND ----------

# MAGIC %md
# MAGIC ### b) Convert to Another Timezone

# COMMAND ----------

ist = pytz.timezone("Asia/Kolkata")
ist_time = local_dt.astimezone(ist)
print("IST Time:", ist_time)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Handling Dates in pandas
# MAGIC You'll often find timestamps as columns in CSVs or APIs.

# COMMAND ----------

data = {"event_id": [1, 2, 3],
         "event_time": ["2025-10-07 21:00:00", "2025-10-07 22:30:00", "2025-10-08 00:15:00"]}

df = pd.DataFrame(data)
df["event_time"] = pd.to_datetime(df["event_time"])
print(df.dtypes)

# COMMAND ----------

df["date"] = df["event_time"].dt.date
df["hour"] = df["event_time"].dt.hour
df["weekday"] = df["event_time"].dt.day_name()
print(df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Filtering by Date Ranges

# COMMAND ----------

filtered = df[df["event_time"] >= "2025-10-07 22:00:00"]
print(filtered)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Real-World Example - Data Freshness Calculation
# MAGIC
# MAGIC Let's say you ingest weather data via API.
# MAGIC  You want to check if the data is fresh (within last 1 hour).

# COMMAND ----------

from datetime import datetime, timezone

last_update = datetime.fromisoformat("2025-10-07T21:30:00+00:00")
now = datetime.now(timezone.utc)

diff = (now - last_update).total_seconds() / 60
if diff < 60:
    print(" Data is fresh (updated within last hour).")
else:
    print(" Data is stale - last updated", round(diff, 1), "minutes ago.")

# COMMAND ----------

# MAGIC %md
# MAGIC # Practice Tasks
# MAGIC
# MAGIC - Parse "2025-09-30 18:45:00" into a datetime object and print day of the week.
# MAGIC -  Add 10 days to the current date and format it as "DD-Mon-YYYY".
# MAGIC -  Convert "2025-10-07T15:00:00Z" (UTC) to IST.
# MAGIC -  Calculate how many hours between two timestamps.
# MAGIC -  Load a CSV with event_time column and create new columns for date, hour, and weekday.

# COMMAND ----------

# MAGIC %md
# MAGIC # Summary
# MAGIC
# MAGIC Date and time handling is the foundation of reliable scheduling, freshness checks, and time-based analytics.
