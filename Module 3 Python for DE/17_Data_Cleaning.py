# Databricks notebook source
# MAGIC %md
# MAGIC Before data reaches your gold layer or dashboards, it must pass through a data quality gate - 
# MAGIC
# MAGIC -  No nulls in critical columns
# MAGIC -  No duplicate records
# MAGIC -  Consistent data types
# MAGIC -  Proper formatting and case normalization
# MAGIC
# MAGIC These "small" fixes ensure reliable analytics and downstream ML models.

# COMMAND ----------

# MAGIC %md
# MAGIC ### 1. Load a Sample Dataset with Issues
# MAGIC We'll intentionally create some dirty data for demonstration.

# COMMAND ----------

import pandas as pd
import numpy as np

employees_df = pd.DataFrame({
    "emp_id": [1, 2, 3, 4, 5, 5, 6],
    "emp_name": ["Akash", "Priya", "Rohan", np.nan, "Neha", "Neha", "Raj"],
    "department_id": [10, 20, 30, 10, np.nan, np.nan, 30],
    "salary": [12000, 8000, None, 11000, 9000, 9000, "17000"],
    "joining_date": ["2023-01-01", "2023-03-10", "2023/02/01", None, "2023-03-25", "2023-03-25", "2023-05-15"]
})

department_df = pd.DataFrame({
    "department_id": [10, 20, 30],
    "department_name": ["Sales", "Marketing", "IT"]
})

# COMMAND ----------

# MAGIC %md
# MAGIC ### 2. Identifying Null Values

# COMMAND ----------

print(employees_df.isnull().sum())

# COMMAND ----------

import seaborn as sns
sns.heatmap(employees_df.isnull(), cbar=False)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 3. Handling Missing Data

# COMMAND ----------

# MAGIC %md
# MAGIC a) Drop rows with nulls (simple approach)

# COMMAND ----------

clean_df = employees_df.dropna()
print(clean_df)

# COMMAND ----------

# MAGIC %md
# MAGIC b) Drop nulls only for specific columns

# COMMAND ----------

clean_df = employees_df.dropna(subset=["emp_name", "salary"])

# COMMAND ----------

# MAGIC %md
# MAGIC c) Fill nulls with default or computed values

# COMMAND ----------

employees_df["department_id"].fillna(0, inplace=True)
employees_df["salary"].fillna(employees_df["salary"].median(), inplace=True)

# COMMAND ----------

# MAGIC %md
# MAGIC ### d) Fill missing names

# COMMAND ----------

employees_df["emp_name"].fillna("Unknown", inplace=True)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 4. Deduplication - Removing Duplicate Records

# COMMAND ----------

# MAGIC %md
# MAGIC a) Identify duplicates

# COMMAND ----------

duplicates = employees_df[employees_df.duplicated()]
print(duplicates)

# COMMAND ----------

# MAGIC %md
# MAGIC b) Drop duplicates

# COMMAND ----------

employees_df = employees_df.drop_duplicates()

# COMMAND ----------

# MAGIC %md
# MAGIC ### 5. Data Type Conversions
# MAGIC
# MAGIC Let's fix mixed data types (salary as string, inconsistent dates).

# COMMAND ----------

# MAGIC %md
# MAGIC a) Convert salary to numeric

# COMMAND ----------

employees_df["salary"] = pd.to_numeric(employees_df["salary"], errors="coerce")
print(employees_df["salary"])

# COMMAND ----------

# MAGIC %md
# MAGIC b) Convert joining_date to datetime

# COMMAND ----------

employees_df["joining_date"] = pd.to_datetime(employees_df["joining_date"], errors="coerce", infer_datetime_format=True)

# COMMAND ----------

# MAGIC %md
# MAGIC c) Replace invalid dates or salary with defaults

# COMMAND ----------

employees_df["joining_date"].fillna(pd.Timestamp("2023-01-01"), inplace=True)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 6. Standardizing Text & Casing

# COMMAND ----------

employees_df["emp_name"] = employees_df["emp_name"].str.strip().str.title()
print(employees_df["emp_name"].head())

# COMMAND ----------

# MAGIC %md
# MAGIC ### 7. Detecting & Handling Outliers (Bonus)
# MAGIC Let's say salaries above 50,000 are unrealistic in this sample.

# COMMAND ----------

outliers = employees_df[employees_df["salary"] > 50000]
print(outliers)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 8. Joining Cleaned Data with Department Info
# MAGIC After cleaning, join to enrich dataset.

# COMMAND ----------

final_df = employees_df.merge(department_df, on="department_id", how="left")
print(final_df)

# COMMAND ----------

final_df.to_csv("/Volumes/thedataengineering_00/data/sampledata/employees_cleaned.csv", index=False)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 10. Real-World Data Cleaning Pattern (ETL Style)

# COMMAND ----------

def clean_employees(df):
    df["emp_name"] = df["emp_name"].fillna("Unknown").str.strip().str.title()
    df["salary"] = pd.to_numeric(df["salary"], errors="coerce").fillna(df["salary"].median())
    df["department_id"] = df["department_id"].fillna(0)
    df["joining_date"] = pd.to_datetime(df["joining_date"], errors="coerce").fillna(pd.Timestamp("2023-01-01"))
    df = df.drop_duplicates(subset=["emp_id"])
    return df

employees_df = clean_employees(employees_df)
final_df = employees_df.merge(department_df, on="department_id", how="left")

# COMMAND ----------

# MAGIC %md
# MAGIC Practice Tasks
# MAGIC
# MAGIC - Identify missing values per column in employees_df.
# MAGIC -  Drop rows with null employee names.
# MAGIC -  Convert salary to numeric and fill missing with median.
# MAGIC -  Remove duplicate employee IDs.
# MAGIC -  Normalize text columns (names, departments).
# MAGIC -  Write the cleaned dataset to employees_cleaned.csv.
