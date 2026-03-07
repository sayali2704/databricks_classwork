# Databricks notebook source
# MAGIC %md
# MAGIC # Pandas Part 3 - GroupBy, Aggregations, and Joins/Merges

# COMMAND ----------

# MAGIC %md
# MAGIC In real-world data pipelines, data engineers frequently:
# MAGIC
# MAGIC - Summarize transactions per customer or department
# MAGIC - Compute metrics (sums, averages, counts)
# MAGIC - Combine multiple datasets into one unified view
# MAGIC
# MAGIC In pandas, this is done with groupby(), aggregate(), and merge() - the same concepts behind SQL's analytical processing.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Lets Build Sample Tables

# COMMAND ----------

import pandas as pd

employees_df = pd.DataFrame({
    "emp_id": [1, 2, 3, 4, 5, 6],
    "emp_name": ["Akash", "Priya", "Rohan", "Neha", "Raj", "Amit"],
    "department_id": [10, 20, 30, 10, 20, 30],
    "salary": [12000, 8000, 15000, 11000, 9000, 17000]
})

department_df = pd.DataFrame({
    "department_id": [10, 20, 30],
    "department_name": ["Sales", "Marketing", "IT"]
})

# COMMAND ----------

# MAGIC %md
# MAGIC ### Intro to groupby() - The SQL GROUP BY Equivalent

# COMMAND ----------

employees_df.groupby("department_id").agg({"salary": "mean"})

# COMMAND ----------

# MAGIC %md
# MAGIC ### Multiple Aggregations

# COMMAND ----------

dept_summary = (
    employees_df
    .groupby("department_id")
    .agg(
        emp_count=("emp_id", "count"),
        avg_salary=("salary", "mean"),
        total_salary=("salary", "sum")
    )
    .reset_index()
)
print(dept_summary)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Grouping by Multiple Columns

# COMMAND ----------

grouped = employees_df.groupby(["department_id", "emp_name"]).size().reset_index(name="count")
print(grouped)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Aggregating Multiple Columns at Once

# COMMAND ----------

salary_summary = (
    employees_df.groupby("department_id")[["salary"]]
    .agg(["min", "max", "mean"])
)
print(salary_summary)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Joining Grouped Results with Department Names

# COMMAND ----------

summary_df = (
    employees_df
    .groupby("department_id")
    .agg(emp_count=("emp_id", "count"), avg_salary=("salary", "mean"))
    .reset_index()
    .merge(department_df, on="department_id", how="left")
)
print(summary_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Using transform() for Per-Row Calculations

# COMMAND ----------

employees_df["dept_avg_salary"] = employees_df.groupby("department_id")["salary"].transform("mean")
print(employees_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Combining GroupBy + Sorting
# MAGIC You can quickly identify top earners per department.

# COMMAND ----------

top_earners = (
    employees_df.sort_values(["department_id", "salary"], ascending=[True, False])
    .groupby("department_id")
    .head(1)
)
print(top_earners)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Joining Multiple DataFrames
# MAGIC If you have more datasets (e.g., employee + department + region), pandas supports multiple joins.

# COMMAND ----------

# Example: Left join employees → department
merged = employees_df.merge(department_df, on="department_id", how="left")
print(merged.head())

# COMMAND ----------

# MAGIC %md
# MAGIC ### Practice Tasks
# MAGIC
# MAGIC - Find total and average salary per department.
# MAGIC -  Join employees with department names after aggregation.
# MAGIC -  Add a new column showing department average salary for each employee.
# MAGIC -  Find top 1 employee (highest salary) per department.
# MAGIC -  Write the final merged output to employee_salary_summary.csv.
