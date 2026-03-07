# Databricks notebook source
# MAGIC %md
# MAGIC # Functions in Python - Writing Reusable Logic

# COMMAND ----------

# MAGIC %md
# MAGIC Imagine you're cleaning 10 different datasets. Each needs null handling, column renaming, and validation.
# MAGIC
# MAGIC If you write the same code ten times - that's manual scripting. If you write it once and reuse it everywhere - that's engineering.

# COMMAND ----------

# MAGIC %md
# MAGIC # Power of Functions
# MAGIC
# MAGIC - Reuse logic across datasets
# MAGIC - Organize your code like building blocks
# MAGIC - Debug and test one piece without breaking the whole pipeline

# COMMAND ----------

# MAGIC %md
# MAGIC # What Is a Function? 
# MAGIC
# MAGIC A function is a named block of code that performs a specific task and can be reused anywhere in your program.
# MAGIC
# MAGIC         def function_name(parameters):
# MAGIC             # logic
# MAGIC             return result

# COMMAND ----------

def greet_user():
    print("Welcome to Python for Data Engineers! Let's get started!!!!!")

# COMMAND ----------

greet_user()

# COMMAND ----------

for i in range(1,6):
    greet_user()

# COMMAND ----------

# MAGIC %md
# MAGIC # 1. Functions with Parameters
# MAGIC
# MAGIC Parameters make your function flexible.

# COMMAND ----------

def calculate_profit(revenue, cost):
    profit = revenue - cost
    return profit

# COMMAND ----------

p = calculate_profit(15000, 9000)
print("Profit:", p)

# COMMAND ----------

# MAGIC %md
# MAGIC # 2. Default Parameters
# MAGIC
# MAGIC You can define default values for parameters.

# COMMAND ----------

def calculate_tax(amount, rate=0.18):
    return amount * rate

# COMMAND ----------

print(calculate_tax(10000))       # Uses default rate
print(calculate_tax(10000, 0.25)) # Override rate

# COMMAND ----------

# MAGIC %md
# MAGIC # 3. Returning Multiple Values
# MAGIC
# MAGIC You can return multiple results as a tuple.

# COMMAND ----------

def compute_metrics(revenue, cost):
    profit = revenue - cost
    margin = (profit / revenue) * 100
    return profit, margin

p, m = compute_metrics(15000, 9000)
print("Profit:", p)
print("Margin:", m, "%")

# COMMAND ----------

# MAGIC %md
# MAGIC # 4. Using Functions in Loops
# MAGIC
# MAGIC Combine what you learned earlier - loops + functions = scalable logic.

# COMMAND ----------

def evaluate_sale(amount):
    if amount > 10000:
        return "High"
    else:
        return "Normal"

sales = [8000, 12000, 9500, 15000]

for s in sales:
    print(s, "→", evaluate_sale(s))

# COMMAND ----------

# MAGIC %md
# MAGIC # 5. Keyword & Positional Arguments
# MAGIC
# MAGIC You can pass parameters by position or by name.

# COMMAND ----------

def describe_customer(name, country):
    print(f"Customer: {name}, Country: {country}")

# Positional
describe_customer("John", "India")

# Keyword
describe_customer(country="US", name="Jane")

# COMMAND ----------

# MAGIC %md
# MAGIC # 6. *args and **kwargs
# MAGIC
# MAGIC Useful when you don't know how many inputs you'll get.

# COMMAND ----------

# MAGIC %md
# MAGIC ### *args → many positional arguments

# COMMAND ----------

def total_amount(*values):
    return sum(values)

print(total_amount(100, 200, 300, 400))

# COMMAND ----------

# MAGIC %md
# MAGIC ### **kwargs → many keyword arguments

# COMMAND ----------

def print_details(**info):
    for key, value in info.items():
        print(key, ":", value)

print_details(name="John", role="Data Engineer", country="India", city="Bangalore", salary=50000)

# COMMAND ----------

# MAGIC %md
# MAGIC ### Data Validation Function

# COMMAND ----------

def validate_record(record):
    if not record.get("id") or record.get("amount", 0) <= 0:
        return False
    return True

records = [
    {"id": 1, "amount": 5000},
    {"id": 2, "amount": 0},
    {"id": None, "amount": 8000}
]

for r in records:
    if validate_record(r):
        print("Valid Record:", r)
    else:
        print("Invalid Record:", r)

# COMMAND ----------

# MAGIC %md
# MAGIC # Functions Returning Other Functions (Advanced Peek)
# MAGIC
# MAGIC You can even define a function that creates another function - a foundation for modular frameworks and decorators.

# COMMAND ----------

def multiplier(factor):
    def multiply(value):
        return value * factor
    return multiply

multiply_me = multiplier(3)
print(multiply_me(20))   # 20

# COMMAND ----------

# MAGIC %md
# MAGIC # Build Your Own ETL Step

# COMMAND ----------

def extract(): 
    return [12000, 8000, 15000, 60000]

def transform(sales):
    return [s for s in sales if s > 10000]

def load(filtered):
    print("Loaded records:", len(filtered))

data = extract()
filtered = transform(data)
load(filtered)
