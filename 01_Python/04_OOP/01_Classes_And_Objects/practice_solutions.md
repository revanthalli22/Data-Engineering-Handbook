# Classes and Objects – Practice Questions and Solutions

## Beginner Level

### Q1. Create an empty Employee class and an object.

```python
class Employee:
    pass

employee1 = Employee()

print(type(employee1))
```

Expected output:

```text
<class '__main__.Employee'>
```

### Q2. Create a class with a company attribute.

```python
class Employee:
    company = "GainInsights"

employee1 = Employee()

print(employee1.company)
```

Output:

```text
GainInsights
```

### Q3. Create two objects with different names.

```python
class Employee:
    pass

employee1 = Employee()
employee2 = Employee()

employee1.name = "Rahul"
employee2.name = "Revanth"

print(employee1.name)
print(employee2.name)
```

Output:

```text
Rahul
Revanth
```

### Q4. Create a method that displays a message.

```python
class Employee:

    def display(self):
        print("Welcome to OOP")

employee1 = Employee()
employee1.display()
```

Output:

```text
Welcome to OOP
```

### Q5. Create a Calculator class.

```python
class Calculator:

    def add(self, a, b):
        return a + b

calculator = Calculator()

print(calculator.add(10, 20))
```

Output:

```text
30
```

### Q6. Create an Employee class with a display method.

```python
class Employee:

    def set_name(self, name):
        self.name = name

    def display(self):
        print("Employee:", self.name)

employee = Employee()
employee.set_name("Revanth")
employee.display()
```

Output:

```text
Employee: Revanth
```

## Intermediate Level

### Q7. Create two employee objects with separate data.

```python
class Employee:

    def set_details(self, name, role):
        self.name = name
        self.role = role

    def display(self):
        print(self.name, self.role)

employee1 = Employee()
employee2 = Employee()

employee1.set_details("Rahul", "Developer")
employee2.set_details("Revanth", "Data Engineer")

employee1.display()
employee2.display()
```

Output:

```text
Rahul Developer
Revanth Data Engineer
```

### Q8. Create a class that calculates total sales.

```python
class Sales:

    def calculate_total(self, amounts):
        return sum(amounts)

sales = Sales()

print(sales.calculate_total([1000, 2000, 3000]))
```

Output:

```text
6000
```

### Q9. Create a class that counts records.

```python
class RecordProcessor:

    def count_records(self, records):
        return len(records)

processor = RecordProcessor()

print(processor.count_records([1, 2, 3, 4, 5]))
```

Output:

```text
5
```

### Q10. Create a class that validates records.

```python
class Validator:

    def validate(self, record):
        return "id" in record and "name" in record

validator = Validator()

print(validator.validate({"id": 1, "name": "Rahul"}))
```

Output:

```text
True
```

## Data Engineering Questions

### Q11. Create a pipeline class that displays source and target.

```python
class Pipeline:

    def configure(self, source, target):
        self.source = source
        self.target = target

    def display(self):
        print("Source:", self.source)
        print("Target:", self.target)

pipeline = Pipeline()

pipeline.configure("PostgreSQL", "Azure SQL")
pipeline.display()
```

Output:

```text
Source: PostgreSQL
Target: Azure SQL
```

### Q12. Create a class to calculate successful transaction amounts.

```python
class TransactionProcessor:

    def calculate_successful_amount(self, records):
        total = 0

        for record in records:
            if record["status"] == "SUCCESS":
                total += record["amount"]

        return total

records = [
    {"amount": 1000, "status": "SUCCESS"},
    {"amount": 2000, "status": "FAILED"},
    {"amount": 3000, "status": "SUCCESS"}
]

processor = TransactionProcessor()

print(processor.calculate_successful_amount(records))
```

Output:

```text
4000
```

## Interview Questions and Answers

1. **What is OOP?**  
   OOP is a programming approach based on classes and objects.

2. **What is a class?**  
   A class is a blueprint for creating objects.

3. **What is an object?**  
   An object is an instance of a class.

4. **What is self?**  
   It refers to the current object.

5. **Is self mandatory as a name?**  
   It is a convention, but the first parameter of an instance method receives the instance automatically.

6. **What is a method?**  
   A function defined inside a class.

7. **What is an attribute?**  
   A variable associated with a class or object.

8. **Can a class have multiple objects?**  
   Yes, any number of objects can be created from a class.

9. **What is a class attribute?**  
   An attribute defined on the class itself.

10. **What is an instance attribute?**  
    An attribute associated with an individual instance.

11. **Can objects have different attribute values?**  
    Yes. Each object can hold its own instance attributes.

12. **How is OOP useful in Data Engineering?**  
    It helps organize ETL logic, database connections, pipeline configurations and data processing components.

## Revision Challenge

Create a `DataValidator` class that:

- Accepts a list of records.
- Checks whether every record has an `id`.
- Counts valid and invalid records.
- Returns a summary dictionary.

Expected output:

```text
{'valid_records': 2, 'invalid_records': 1}
```

Solution:

```python
class DataValidator:

    def validate(self, records):
        valid = 0
        invalid = 0

        for record in records:
            if record.get("id") is not None:
                valid += 1
            else:
                invalid += 1

        return {
            "valid_records": valid,
            "invalid_records": invalid
        }

records = [
    {"id": 101, "name": "A"},
    {"id": 102, "name": "B"},
    {"name": "C"}
]

validator = DataValidator()

print(validator.validate(records))
```
