# Built-in Modules – Python Examples

# 01. Import complete module
import math

print("01. Square root:", math.sqrt(25))
print("Pi:", math.pi)


# 02. Import a specific function
from math import ceil, floor

print("\n02. Ceiling:", ceil(10.2))
print("Floor:", floor(10.8))


# 03. Import with alias
import datetime as dt

print("\n03. Current date:", dt.date.today())


# 04. Math factorial
print("\n04. Factorial:", math.factorial(5))


# 05. Math power
print("\n05. Power:", math.pow(2, 3))


# 06. Random integer
import random

random_number = random.randint(1, 10)
print("\n06. Random number:", random_number)


# 07. Random choice
environments = ["DEV", "QA", "PROD"]

selected_environment = random.choice(environments)
print("\n07. Selected environment:", selected_environment)


# 08. Random sample
sample_ids = random.sample(range(100, 111), 3)
print("\n08. Sample IDs:", sample_ids)


# 09. Current date
from datetime import date

today = date.today()
print("\n09. Today:", today)


# 10. Date arithmetic
from datetime import timedelta

tomorrow = today + timedelta(days=1)
print("\n10. Tomorrow:", tomorrow)


# 11. Format datetime
from datetime import datetime

current_time = datetime.now()
formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S")

print("\n11. Formatted timestamp:", formatted_time)


# 12. Parse date string
date_text = "2026-12-03"

parsed_date = datetime.strptime(date_text, "%Y-%m-%d")
print("\n12. Parsed date:", parsed_date)


# 13. Operating system current directory
import os

print("\n13. Current directory:", os.getcwd())


# 14. Check path existence
print("\n14. Current directory exists:", os.path.exists("."))


# 15. List directory contents
print("\n15. Directory entries:", os.listdir(".")[:5])


# 16. Join paths
file_path = os.path.join("data", "customers.csv")
print("\n16. Joined path:", file_path)


# 17. Python version
import sys

print("\n17. Python version:", sys.version)


# 18. Platform
print("\n18. Platform:", sys.platform)


# 19. JSON Python dictionary to string
import json

customer = {
    "customer_id": 101,
    "name": "Ravi",
    "city": "Chennai"
}

json_text = json.dumps(customer)
print("\n19. JSON string:", json_text)


# 20. JSON string to Python dictionary
loaded_customer = json.loads(json_text)

print("\n20. Customer name:", loaded_customer["name"])


# 21. JSON pretty printing
pretty_json = json.dumps(customer, indent=4)
print("\n21. Pretty JSON:")
print(pretty_json)


# 22. Count pipeline statuses
from collections import Counter

statuses = [
    "SUCCESS",
    "FAILED",
    "SUCCESS",
    "SUCCESS",
    "FAILED"
]

status_counts = Counter(statuses)

print("\n22. Status counts:", status_counts)


# 23. Most common status
print("\n23. Most common:", status_counts.most_common(1))


# 24. defaultdict grouping
from collections import defaultdict

sales_by_region = defaultdict(list)

sales_by_region["South"].append(1000)
sales_by_region["South"].append(1500)
sales_by_region["North"].append(2000)

print("\n24. Grouped sales:", dict(sales_by_region))


# 25. deque operations
from collections import deque

pipeline_queue = deque(["LOAD", "TRANSFORM"])

pipeline_queue.append("VALIDATE")
pipeline_queue.appendleft("EXTRACT")

print("\n25. Pipeline queue:", pipeline_queue)


# 26. pathlib file path
from pathlib import Path

path = Path("data") / "orders.csv"

print("\n26. Path:", path)
print("File name:", path.name)
print("Extension:", path.suffix)


# 27. pathlib existence check
print("\n27. Path exists:", path.exists())


# 28. Count records by status
records = [
    {"id": 1, "status": "SUCCESS"},
    {"id": 2, "status": "FAILED"},
    {"id": 3, "status": "SUCCESS"}
]

counts = Counter(record["status"] for record in records)

print("\n28. Record counts:", dict(counts))


# 29. Generate a pipeline run timestamp
run_timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

print("\n29. Pipeline timestamp:", run_timestamp)


# 30. Calculate a batch total
batch_sizes = [100, 200, 150, 250]

total_records = sum(batch_sizes)

print("\n30. Total records:", total_records)
