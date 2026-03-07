# Databricks notebook source
# MAGIC %md
# MAGIC # Pandas Part 2 - Filtering, Sorting, and Selecting Columns

# COMMAND ----------

# MAGIC %md
# MAGIC In data engineering, you often:
# MAGIC   
# MAGIC - Filter data based on conditions (e.g., WHERE salary > 10000)
# MAGIC - Sort results (ORDER BY salary DESC)
# MAGIC - Select only certain columns for downstream pipelines
# MAGIC
# MAGIC In pandas, these operations are simple, readable, and chainable, allowing you to express SQL-like logic entirely in Python.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Let's Load Our Sample Tables

# COMMAND ----------

import pandas as pd

# Employees table
employees_df = pd.DataFrame({
    "emp_id": [1, 2, 3, 4, 5],
    "emp_name": ["Akash", "Priya", "Rohan", "Neha", "Raj"],
    "department_id": [10, 20, 30, 10, 20],
    "salary": [12000, 8000, 15000, 11000, 9000]
})

# Department table
department_df = pd.DataFrame({
    "department_id": [10, 20, 30],
    "department_name": ["Sales", "Marketing", "IT"]
})

# COMMAND ----------

# MAGIC %md
# MAGIC ### Selecting Columns - Like SQL SELECT

# COMMAND ----------

employees_df["emp_name"]

# COMMAND ----------

employees_df[["emp_name", "salary"]]

# COMMAND ----------

# MAGIC %md
# MAGIC It selects all rows (:) and only the 2nd and 4th columns (index positions [1, 3]) from the DataFrame. In this case, it returns the emp_name and salary columns.
# MAGIC
# MAGIC In pandas, .loc[] is a label-based selector used to access rows and columns by their names (labels) rather than index numbers.

# COMMAND ----------

# MAGIC %md
# MAGIC column -> 0, 1,2,3

# COMMAND ----------

employees_df.iloc[2:5, [0,2]]

# COMMAND ----------

# MAGIC %md
# MAGIC ### Filtering Rows - Like SQL WHERE

# COMMAND ----------

print(employees_df["salary"])

# COMMAND ----------

high_salary = employees_df[employees_df["salary"] > 10000]
print(high_salary)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Multiple Conditions with & and |

# COMMAND ----------

filtered = employees_df[
    (employees_df["salary"] > 9000) & 
    (employees_df["department_id"] == 10)
]

print(filtered)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Using .isin() for "IN" Condition

# COMMAND ----------

filtered = employees_df[employees_df["department_id"].isin([10, 30])]

print(filtered)

# COMMAND ----------

filtered = employees_df[employees_df["emp_name"].str.startswith("R")]

print(filtered)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Sorting Rows - Like SQL ORDER BY

# COMMAND ----------

sorted_df = employees_df.sort_values(by="salary", ascending=False)
print(sorted_df)

# COMMAND ----------

sorted_multi = employees_df.sort_values(by=["department_id", "salary"], ascending=[True, False])
print(sorted_multi)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Selecting Columns After Filter

# COMMAND ----------

employees_df.loc[employees_df["salary"] > 10000, ["emp_name", "salary"]]

# COMMAND ----------

# MAGIC %md
# MAGIC ### Merging Back with Departments

# COMMAND ----------

merged_df = employees_df.merge(department_df, on="department_id", how="left")
filtered_df = merged_df[merged_df["department_name"] == "Sales"]
print(filtered_df)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Chaining Operations (ETL Style)
# MAGIC
# MAGIC You can combine filters, sorting, and selection in one flow:

# COMMAND ----------

result = (
    employees_df
    .query("salary > 9000")
    .sort_values("salary", ascending=False)
    [["emp_name", "salary"]]
)
print(result)

# COMMAND ----------

# MAGIC %md
# MAGIC Pandas lets you express SQL logic directly in Python - essential for flexible, code-driven data transformations.Practice Tasks
# MAGIC
# MAGIC - Select only emp_name and salary columns.
# MAGIC -  Filter employees where salary > 9000 and department_id = 10.
# MAGIC -  Sort employees by salary descending.
# MAGIC -  Join employees with department and select only emp_name, department_name, salary.
# MAGIC -  Use .query() to filter employees earning above 10,000 in "Sales".
