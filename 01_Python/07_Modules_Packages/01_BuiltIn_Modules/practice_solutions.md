# Built-in Modules – Practice Solutions

## Q1. Import the math module and calculate the square root of 144.

```python
import math

print(math.sqrt(144))
```

Output:
```text
12.0
```

## Q2. Calculate the factorial of 6.

```python
import math

print(math.factorial(6))
```

Output:
```text
720
```

## Q3. Round 15.3 upward and downward.

```python
import math

print(math.ceil(15.3))
print(math.floor(15.3))
```

Output:
```text
16
15
```

## Q4. Select one environment randomly.

```python
import random

environments = ["DEV", "QA", "PROD"]

print(random.choice(environments))
```

Output: One of `DEV`, `QA`, or `PROD`.

## Q5. Generate a random integer between 1 and 100.

```python
import random

print(random.randint(1, 100))
```

Output: A random integer from 1 through 100.

## Q6. Display today's date.

```python
from datetime import date

print(date.today())
```

Output: The current date in `YYYY-MM-DD` format.

## Q7. Add 7 days to a date.

```python
from datetime import date, timedelta

today = date(2026, 12, 3)

print(today + timedelta(days=7))
```

Output:
```text
2026-12-10
```

## Q8. Convert a date string into a datetime object.

```python
from datetime import datetime

value = datetime.strptime("2026-12-03", "%Y-%m-%d")

print(value)
```

Output:
```text
2026-12-03 00:00:00
```

## Q9. Format a datetime object as YYYY-MM-DD.

```python
from datetime import datetime

value = datetime(2026, 12, 3, 14, 30)

print(value.strftime("%Y-%m-%d"))
```

Output:
```text
2026-12-03
```

## Q10. Check whether a file exists.

```python
from pathlib import Path

file_path = Path("customers.csv")

print(file_path.exists())
```

Output depends on whether the file exists in the current working directory.

## Q11. Convert a dictionary into a JSON string.

```python
import json

data = {"id": 101, "name": "Ravi"}

result = json.dumps(data)

print(result)
```

Output:
```text
{"id": 101, "name": "Ravi"}
```

## Q12. Convert a JSON string into a dictionary.

```python
import json

json_text = '{"id": 101, "name": "Ravi"}'

data = json.loads(json_text)

print(data["name"])
```

Output:
```text
Ravi
```

## Q13. Count the number of SUCCESS and FAILED statuses.

```python
from collections import Counter

statuses = ["SUCCESS", "FAILED", "SUCCESS", "SUCCESS"]

counts = Counter(statuses)

print(dict(counts))
```

Output:
```text
{'SUCCESS': 3, 'FAILED': 1}
```

## Q14. Group sales amounts by region using defaultdict.

```python
from collections import defaultdict

sales = defaultdict(list)

sales["South"].append(1000)
sales["South"].append(1500)
sales["North"].append(2000)

print(dict(sales))
```

Output:
```text
{'South': [1000, 1500], 'North': [2000]}
```

## Q15. Use pathlib to create a path for a file.

```python
from pathlib import Path

file_path = Path("data") / "orders.csv"

print(file_path.name)
print(file_path.suffix)
```

Output:
```text
orders.csv
.csv
```

## Q16. Find the total records across batches.

```python
batch_counts = [100, 200, 300]

print(sum(batch_counts))
```

Output:
```text
600
```

## Q17. Print the Python version.

```python
import sys

print(sys.version)
```

Output: The Python version installed on your computer.

## Q18. Count records by status from a list of dictionaries.

```python
from collections import Counter

records = [
    {"id": 1, "status": "SUCCESS"},
    {"id": 2, "status": "FAILED"},
    {"id": 3, "status": "SUCCESS"}
]

result = Counter(row["status"] for row in records)

print(dict(result))
```

Output:
```text
{'SUCCESS': 2, 'FAILED': 1}
```

## Q19. Find the current working directory.

```python
import os

print(os.getcwd())
```

Output: The current working directory on your computer.

## Q20. Create a formatted pipeline timestamp.

```python
from datetime import datetime

timestamp = datetime(2026, 12, 3, 14, 30)

print(timestamp.strftime("%Y-%m-%d %H:%M:%S"))
```

Output:
```text
2026-12-03 14:30:00
```
