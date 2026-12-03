# Instance, Class and Static Methods – Practice Solutions

## Beginner Questions

### Q1. Create an instance method.

```python
class Employee:

    def display(self):
        print("Employee details")

employee = Employee()
employee.display()
```

Output:

```text
Employee details
```

### Q2. Create a class method.

```python
class Employee:

    company = "GainInsights"

    @classmethod
    def display_company(cls):
        print(cls.company)

Employee.display_company()
```

Output:

```text
GainInsights
```

### Q3. Create a static method.

```python
class Calculator:

    @staticmethod
    def multiply(a, b):
        return a * b

print(Calculator.multiply(5, 4))
```

Output:

```text
20
```

### Q4. Update a class attribute using a class method.

```python
class Employee:

    company = "Company A"

    @classmethod
    def update_company(cls, name):
        cls.company = name

Employee.update_company("Company B")

print(Employee.company)
```

Output:

```text
Company B
```

### Q5. Validate a number using a static method.

```python
class Validator:

    @staticmethod
    def is_positive(number):
        return number > 0

print(Validator.is_positive(10))
```

Output:

```text
True
```

## Intermediate Questions

### Q6. Create all three method types in one class.

```python
class Employee:

    company = "GainInsights"

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)

    @classmethod
    def display_company(cls):
        print(cls.company)

    @staticmethod
    def welcome():
        print("Welcome")

employee = Employee("Revanth")

employee.display()
Employee.display_company()
Employee.welcome()
```

Output:

```text
Revanth
GainInsights
Welcome
```

### Q7. Create an alternative constructor.

```python
class Employee:

    def __init__(self, name):
        self.name = name

    @classmethod
    def from_record(cls, record):
        return cls(record["name"])

employee = Employee.from_record({"name": "Rahul"})

print(employee.name)
```

Output:

```text
Rahul
```

### Q8. Create a class-level counter.

```python
class Employee:

    count = 0

    def __init__(self):
        Employee.count += 1

employee1 = Employee()
employee2 = Employee()
employee3 = Employee()

print(Employee.count)
```

Output:

```text
3
```

## Data Engineering Questions

### Q9. Create a pipeline configuration class.

```python
class PipelineConfig:

    batch_size = 1000

    @classmethod
    def update_batch_size(cls, size):
        cls.batch_size = size

PipelineConfig.update_batch_size(5000)

print(PipelineConfig.batch_size)
```

Output:

```text
5000
```

### Q10. Validate a source using a static method.

```python
class SourceValidator:

    @staticmethod
    def validate(source):
        return source in ["PostgreSQL", "MySQL"]

print(SourceValidator.validate("PostgreSQL"))
print(SourceValidator.validate("Excel"))
```

Output:

```text
True
False
```

### Q11. Use an instance method to count records.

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

1. **What are the three method types?**  
   Instance, class and static methods.

2. **What does an instance method receive?**  
   The current object through `self`.

3. **What does a class method receive?**  
   The class through `cls`.

4. **What does a static method receive automatically?**  
   Neither an instance nor a class.

5. **Which decorator defines a class method?**  
   `@classmethod`.

6. **Which decorator defines a static method?**  
   `@staticmethod`.

7. **Can a class method change class attributes?**  
   Yes, using `cls`.

8. **Can a static method access instance attributes directly?**  
   No, not automatically.

9. **What is a factory method?**  
   A method, often a class method, that creates and returns an object.

10. **When should we use an instance method?**  
    When behavior depends on an object's data.

11. **When should we use a class method?**  
    When behavior operates on class-level state or constructs instances.

12. **When should we use a static method?**  
    When related utility logic does not require instance or class state.

## Revision Challenge

Create a `PipelineConfig` class containing:

- An instance method to display source and target.
- A class method to change the default batch size.
- A static method to validate whether a batch size is positive.

Expected output:

```text
Source: PostgreSQL
Target: Azure SQL
Batch size: 5000
Valid batch size: True
```

Solution:

```python
class PipelineConfig:

    default_batch_size = 1000

    def __init__(self, source, target):
        self.source = source
        self.target = target

    def display(self):
        print("Source:", self.source)
        print("Target:", self.target)

    @classmethod
    def update_batch_size(cls, size):
        cls.default_batch_size = size

    @staticmethod
    def validate_batch_size(size):
        return size > 0

config = PipelineConfig("PostgreSQL", "Azure SQL")

PipelineConfig.update_batch_size(5000)

config.display()
print("Batch size:", PipelineConfig.default_batch_size)
print("Valid batch size:", PipelineConfig.validate_batch_size(5000))
```
