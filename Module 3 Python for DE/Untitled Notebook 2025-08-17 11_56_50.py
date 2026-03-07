# Databricks notebook source
name = "Alice"  # String
age = 30         # Integer
salary = 75000.50  # Float
is_employee = True  # Boolean

print(name, age, salary, is_employee)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Type Casting

# COMMAND ----------

age_str = str(age)
salary_str = str(salary)

print(age_str)
print(salary_str)

# COMMAND ----------

# MAGIC %md
# MAGIC ### 1.2 Conditional Statements

# COMMAND ----------

# Using if-else conditions
age = 10

if age > 25:
    print("Eligible for senior role")
else:
    print("Entry-level role")

# COMMAND ----------

salary = 95000

if salary > 100000:
    risk = "High"
elif 50000 <= salary <= 100000:
    risk = "Medium"
else:
    risk = "Low"

print(f"Salary: ₹{salary} → Risk Category: {risk}")
