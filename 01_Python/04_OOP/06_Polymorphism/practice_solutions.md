# Polymorphism – Practice Questions and Solutions

## Beginner Questions

### Q1. Demonstrate method overriding.

```python
class Employee:

    def role(self):
        print("Employee")

class DataEngineer(Employee):

    def role(self):
        print("Data Engineer")

DataEngineer().role()
```

Output:

```text
Data Engineer
```

### Q2. Create two classes with the same method.

```python
class PostgreSQL:

    def extract(self):
        print("PostgreSQL")

class MySQL:

    def extract(self):
        print("MySQL")

PostgreSQL().extract()
MySQL().extract()
```

Output:

```text
PostgreSQL
MySQL
```

### Q3. Demonstrate duck typing.

```python
class Database:

    def connect(self):
        print("Database connected")

class API:

    def connect(self):
        print("API connected")

def run(source):
    source.connect()

run(Database())
run(API())
```

Output:

```text
Database connected
API connected
```

### Q4. Use a common method for two calculations.

```python
class Addition:

    def calculate(self, a, b):
        return a + b

class Multiplication:

    def calculate(self, a, b):
        return a * b

for obj in [Addition(), Multiplication()]:
    print(obj.calculate(10, 5))
```

Output:

```text
15
50
```

### Q5. Demonstrate operator overloading.

```python
class Amount:

    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Amount(self.value + other.value)

a = Amount(100)
b = Amount(200)

print((a + b).value)
```

Output:

```text
300
```

## Intermediate Questions

### Q6. Create a flexible add method using *args.

```python
class Calculator:

    def add(self, *args):
        return sum(args)

calculator = Calculator()

print(calculator.add(10, 20, 30))
```

Output:

```text
60
```

### Q7. Create two source classes with a common extraction method.

```python
class PostgreSQL:

    def extract(self):
        return [1, 2, 3]

class API:

    def extract(self):
        return [4, 5]

def process(source):
    print(len(source.extract()))

process(PostgreSQL())
process(API())
```

Output:

```text
3
2
```

### Q8. Override a parent method and call the parent implementation.

```python
class BasePipeline:

    def run(self):
        print("Starting")

class SalesPipeline(BasePipeline):

    def run(self):
        super().run()
        print("Loading sales")

SalesPipeline().run()
```

Output:

```text
Starting
Loading sales
```

## Data Engineering Questions

### Q9. Build a common extraction processor.

```python
class PostgreSQLSource:

    def extract(self):
        return [100, 200, 300]

class APISource:

    def extract(self):
        return [400, 500]

def process_source(source):
    records = source.extract()
    print("Records:", len(records))

process_source(PostgreSQLSource())
process_source(APISource())
```

Output:

```text
Records: 3
Records: 2
```

### Q10. Use polymorphism for different validators.

```python
class CustomerValidator:

    def validate(self, record):
        return "customer_id" in record

class OrderValidator:

    def validate(self, record):
        return "order_id" in record

print(CustomerValidator().validate({"customer_id": 101}))
print(OrderValidator().validate({"order_id": 501}))
```

Output:

```text
True
True
```

## Interview Questions and Answers

1. **What is polymorphism?**  
   The same operation or interface can work differently for different objects.

2. **What is method overriding?**  
   A child class provides its own implementation of an inherited method.

3. **What is method overloading?**  
   Multiple methods with the same name but different signatures. Python does not support traditional signature-based overloading through repeated definitions.

4. **How can Python handle different numbers of arguments?**  
   Using default arguments, `*args` and `**kwargs`.

5. **What is duck typing?**  
   An object is usable if it supports the required behavior, regardless of its exact class.

6. **What is operator overloading?**  
   Defining how operators work with custom objects using special methods.

7. **What is `__add__()`?**  
   A special method used to customize the behavior of the `+` operator.

8. **What is the difference between overriding and overloading?**  
   Overriding changes inherited behavior; overloading refers to different parameter signatures under the same method name.

9. **Give a Data Engineering example.**  
   Different data source classes can implement the same `extract()` method.

10. **What is the advantage of polymorphism?**  
    It allows common processing code to work with different implementations.

11. **Can unrelated classes participate in polymorphism?**  
    Yes. Duck typing allows unrelated classes to work with the same function if they support the required behavior.

12. **Can built-in functions demonstrate polymorphism?**  
    Yes. For example, `len()` works with strings, lists, tuples and dictionaries.

## Revision Challenge

Create two source classes, `PostgreSQLSource` and `API_Source`, each implementing `extract()`. Write one common function that calls `extract()` and displays the number of records.

Expected output:

```text
Source records: 3
Source records: 2
```

Solution:

```python
class PostgreSQLSource:

    def extract(self):
        return [1, 2, 3]

class API_Source:

    def extract(self):
        return [4, 5]

def run_extraction(source):
    records = source.extract()
    print("Source records:", len(records))

run_extraction(PostgreSQLSource())
run_extraction(API_Source())
```
