# Databricks notebook source
# MAGIC %md
# MAGIC # Operators & Expressions in Python

# COMMAND ----------

# MAGIC %md
# MAGIC ### Why This Topic Matters
# MAGIC Every data transformation you perform - from calculating sales growth to comparing timestamps or filtering rows - ultimately uses operators and expressions.
# MAGIC
# MAGIC Whether you're writing:
# MAGIC
# MAGIC - a filter condition (if revenue > 10000:),
# MAGIC - a derived column (profit = revenue - cost),
# MAGIC - or a data validation rule (if price == 0 or quantity == 0:),
# MAGIC
# MAGIC you are using operators.
# MAGIC Understanding how they behave is the difference between a pipeline that works and one that silently produces wrong results.

# COMMAND ----------

# MAGIC %md
# MAGIC # What Are Operators?
# MAGIC
# MAGIC Operators are special symbols or keywords that perform operations on values (also called operands).
# MAGIC
# MAGIC ## Operators + Operands = Expressions

# COMMAND ----------

#Lets take an example of a subtraction operation

revenue = 12000
cost = 7000

profit = revenue - cost

print(profit)

# COMMAND ----------

price = 10
qty = 100

total_sales = price * qty

print(total_sales)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Comparison Operator
# MAGIC
# MAGIC ==, !=, >, <, >=, <=>

# COMMAND ----------

revenue = 12000
target = 100000

print("Target achieved?", revenue >= target)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Logical Operators
# MAGIC
# MAGIC Used to combine multiple conditions - often inside if statements.
# MAGIC
# MAGIC and, or, not

# COMMAND ----------

revenue = 12000
cost = 7000

if(revenue > 10000 and cost < 8000):
  print("Profitable")
else:
    print("Not profitable")

# COMMAND ----------

# MAGIC %md
# MAGIC # Assignment Operators
# MAGIC
# MAGIC Used to store results in variables.
# MAGIC
# MAGIC - = Assignment Operator
# MAGIC - += Add and assign
# MAGIC - -= Subtract and assign
# MAGIC - *= multiply and assign
# MAGIC - /= Divide and assign
# MAGIC %= modulus and assign

# COMMAND ----------

records = 100

records += 100 (record = record + 100)

print(records)

# COMMAND ----------

# MAGIC %md
# MAGIC # Combining Expressions
# MAGIC
# MAGIC You can chain multiple operations together:

# COMMAND ----------

revenue = 100000
cost = 75000
profit_margin = (revenue - cost) / revenue * 100

print("Profit Margin:", profit_margin, "%")

# COMMAND ----------

# MAGIC %md
# MAGIC This kind of calculation appears everywhere in data pipelines - think of it as the Python equivalent of a SQL computed column.

# COMMAND ----------

test = 100 + 100*2
print(test)

# COMMAND ----------

test = (100 + 100)*2
print(test)

# COMMAND ----------

# MAGIC %md
# MAGIC # Operator Precedence
# MAGIC
# MAGIC Python evaluates expressions from left to right but respects operator priority.
# MAGIC  Parentheses () always come first.
# MAGIC
# MAGIC Order of precedence:
# MAGIC
# MAGIC - ()  Brackets
# MAGIC - **  Orders
# MAGIC - *, /, //, %   Division, Multiplication
# MAGIC - +, -       Addition, Substraction
# MAGIC - Comparison (>, <, etc.)
# MAGIC - Logical (and, or, not)
# MAGIC
# MAGIC (BODMAS - Brackets, Orders, Division, Multiplication, Addition, Substraction)

# COMMAND ----------

result = 10 + 5 * 2
print(result)     # 20 because * runs before +

# COMMAND ----------

result = (10 + 5) * 2
print(result)     # 20 because * runs before +

# COMMAND ----------

result = (10 + 5) ** 2

# COMMAND ----------

# MAGIC %md
# MAGIC ##  Mini Challenge - Eligibility for Reward

# COMMAND ----------

salary = 80000
bonus = 5000
tax_rate = 0.18

# Calculate net salary after tax
net_salary = (salary + bonus) - (salary * tax_rate)
print("Net Salary:", net_salary)

# Check if eligible for performance reward
if net_salary > 70000 and bonus > 0:
    print("Eligible for reward!")
else:
    print("Not eligible.")

# COMMAND ----------

# MAGIC %md
# MAGIC # Summary
# MAGIC
# MAGIC Operators are building blocks for all expressions and conditions.
# MAGIC
# MAGIC - Arithmetic → calculations
# MAGIC - Comparison → conditions
# MAGIC - Logical → combine conditions
# MAGIC - Assignment → store results
# MAGIC
# MAGIC Together, they help data engineers transform, compare, and validate data efficiently - whether inside a pandas transformation or an ETL function.
