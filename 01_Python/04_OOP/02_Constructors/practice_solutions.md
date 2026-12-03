# Constructors – Practice Questions and Solutions

## Beginner Questions

### Q1. Create a class with a basic initializer.

```python
class Employee:

    def __init__(self):
        print("Employee created")

employee = Employee()
```

Output:

```text
Employee created
```

### Q2. Initialize employee name.

```python
class Employee:

    def __init__(self, name):
        self.name = name

employee = Employee("Revanth")

print(employee.name)
```

Output:

```text
Revanth
```

### Q3. Initialize employee name and role.

```python
class Employee:

    def __init__(self, name, role):
        self.name = name
        self.role = role

employee = Employee("Rahul", "Developer")

print(employee.name)
print(employee.role)
```

Output:

```text
Rahul
Developer
```

### Q4. Use a default role.

```python
class Employee:

    def __init__(self, name, role="Data Engineer"):
        self.name = name
        self.role = role

employee = Employee("Revanth")

print(employee.role)
```

Output:

```text
Data Engineer
```

### Q5. Create two independent objects.

```python
class Employee:

    def __init__(self, name):
        self.name = name

employee1 = Employee("A")
employee2 = Employee("B")

print(employee1.name)
print(employee2.name)
```

Output:

```text
A
B
```

## Intermediate Questions

### Q6. Create a Calculator initialized with a number.

```python
class Calculator:

    def __init__(self, number):
        self.number = number

    def square(self):
        return self.number ** 2

calculator = Calculator(6)

print(calculator.square())
```

Output:

```text
36
```

### Q7. Validate salary during initialization.

```python
class Employee:

    def __init__(self, salary):
        if salary < 0:
            raise ValueError("Invalid salary")

        self.salary = salary

employee = Employee(30000)

print(employee.salary)
```

Output:

```text
30000
```

### Q8. Initialize a list safely.

```python
class Pipeline:

    def __init__(self, tasks=None):
        self.tasks = [] if tasks is None else tasks

pipeline1 = Pipeline()
pipeline2 = Pipeline()

pipeline1.tasks.append("Extract")

print(pipeline1.tasks)
print(pipeline2.tasks)
```

Output:

```text
['Extract']
[]
```

### Q9. Create a customer object.

```python
class Customer:

    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name

customer = Customer(101, "Rahul")

print(customer.customer_id, customer.name)
```

Output:

```text
101 Rahul
```

## Data Engineering Questions

### Q10. Initialize an ETL pipeline.

```python
class ETLPipeline:

    def __init__(self, source, target, mode="incremental"):
        self.source = source
        self.target = target
        self.mode = mode

pipeline = ETLPipeline("PostgreSQL", "Azure SQL")

print(pipeline.source)
print(pipeline.target)
print(pipeline.mode)
```

Output:

```text
PostgreSQL
Azure SQL
incremental
```

### Q11. Initialize a batch processor.

```python
class BatchProcessor:

    def __init__(self, batch_size=1000):
        self.batch_size = batch_size

processor = BatchProcessor(5000)

print(processor.batch_size)
```

Output:

```text
5000
```

### Q12. Initialize and count records.

```python
class RecordProcessor:

    def __init__(self, records):
        self.records = records

    def count(self):
        return len(self.records)

processor = RecordProcessor([1, 2, 3, 4])

print(processor.count())
```

Output:

```text
4
```

## Interview Questions and Answers

1. **What is a constructor?**  
   It is commonly used to describe object initialization in OOP. Python uses `__init__()` as its initializer.

2. **What is `__init__()`?**  
   A special method that initializes an instance during normal construction.

3. **When is `__init__()` executed?**  
   Automatically during normal object construction.

4. **What is self?**  
   It refers to the current instance.

5. **Can `__init__()` take arguments?**  
   Yes. It can receive parameters to initialize instance attributes.

6. **Can `__init__()` have default arguments?**  
   Yes.

7. **What is the difference between `__new__()` and `__init__()`?**  
   `__new__()` creates the instance; `__init__()` initializes it.

8. **Can we define two initializers in one class?**  
   Only the last definition of `__init__` remains effective. Use default arguments or alternative class methods for different construction patterns.

9. **What happens if `__init__()` returns a string?**  
   Python raises a `TypeError`; `__init__()` must return `None`.

10. **What happens when no initializer is defined?**  
    The inherited initializer is used.

11. **Why use constructors in ETL development?**  
    To initialize source, target, load mode, batch size and other processing settings.

12. **Why use None for mutable default values?**  
    To ensure that each object can receive a fresh mutable collection rather than sharing one default list.

## Revision Challenge

Create a `Pipeline` class with:

- Source.
- Target.
- Load mode defaulting to `incremental`.
- Batch size defaulting to 1000.

Expected output:

```text
Source: PostgreSQL
Target: Azure SQL
Load Mode: incremental
Batch Size: 1000
```

Solution:

```python
class Pipeline:

    def __init__(self, source, target, load_mode="incremental", batch_size=1000):
        self.source = source
        self.target = target
        self.load_mode = load_mode
        self.batch_size = batch_size

    def display(self):
        print("Source:", self.source)
        print("Target:", self.target)
        print("Load Mode:", self.load_mode)
        print("Batch Size:", self.batch_size)

pipeline = Pipeline("PostgreSQL", "Azure SQL")

pipeline.display()
```
