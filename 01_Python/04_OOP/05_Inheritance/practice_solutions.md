# Inheritance – Practice Questions and Solutions

## Beginner Questions

### Q1. Create a parent and child class.

```python
class Employee:

    def display(self):
        print("Employee")

class DataEngineer(Employee):
    pass

DataEngineer().display()
```

Output:

```text
Employee
```

### Q2. Add a method to the child class.

```python
class Employee:

    def display(self):
        print("Employee")

class DataEngineer(Employee):

    def process(self):
        print("Processing data")

obj = DataEngineer()

obj.display()
obj.process()
```

Output:

```text
Employee
Processing data
```

### Q3. Create multilevel inheritance.

```python
class Company:
    def company(self):
        print("GainInsights")

class Employee(Company):
    pass

class DataEngineer(Employee):
    pass

DataEngineer().company()
```

Output:

```text
GainInsights
```

### Q4. Create hierarchical inheritance.

```python
class Employee:

    def display(self):
        print("Employee")

class DataEngineer(Employee):
    pass

class Analyst(Employee):
    pass

DataEngineer().display()
Analyst().display()
```

Output:

```text
Employee
Employee
```

### Q5. Create multiple inheritance.

```python
class Database:

    def connect(self):
        print("Database connected")

class Logger:

    def log(self):
        print("Logging")

class Pipeline(Database, Logger):
    pass

pipeline = Pipeline()

pipeline.connect()
pipeline.log()
```

Output:

```text
Database connected
Logging
```

## Intermediate Questions

### Q6. Use super() in a child initializer.

```python
class Employee:

    def __init__(self, name):
        self.name = name

class DataEngineer(Employee):

    def __init__(self, name, skill):
        super().__init__(name)
        self.skill = skill

obj = DataEngineer("Revanth", "PySpark")

print(obj.name)
print(obj.skill)
```

Output:

```text
Revanth
PySpark
```

### Q7. Override a parent method.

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

### Q8. Call the parent method using super().

```python
class Employee:

    def display(self):
        print("Employee")

class DataEngineer(Employee):

    def display(self):
        super().display()
        print("Data Engineer")

DataEngineer().display()
```

Output:

```text
Employee
Data Engineer
```

### Q9. Display the MRO.

```python
class A:
    pass

class B(A):
    pass

class C(B):
    pass

print(C.mro())
```

Output:

```text
[<class '__main__.C'>, <class '__main__.B'>, <class '__main__.A'>, <class 'object'>]
```

## Data Engineering Questions

### Q10. Create a base data source and a PostgreSQL source.

```python
class DataSource:

    def connect(self):
        print("Source connected")

class PostgreSQLSource(DataSource):

    def extract(self):
        print("Data extracted")

source = PostgreSQLSource()

source.connect()
source.extract()
```

Output:

```text
Source connected
Data extracted
```

### Q11. Reuse record counting logic.

```python
class BaseProcessor:

    def count_records(self, records):
        return len(records)

class SalesProcessor(BaseProcessor):
    pass

processor = SalesProcessor()

print(processor.count_records([1, 2, 3, 4]))
```

Output:

```text
4
```

### Q12. Extend a base pipeline.

```python
class BasePipeline:

    def start(self):
        print("Pipeline started")

class SalesPipeline(BasePipeline):

    def load(self):
        print("Sales data loaded")

pipeline = SalesPipeline()

pipeline.start()
pipeline.load()
```

Output:

```text
Pipeline started
Sales data loaded
```

## Interview Questions and Answers

1. **What is inheritance?**  
   A feature that lets a child class reuse and extend a parent class.

2. **What is a base class?**  
   The class whose members are inherited.

3. **What is a derived class?**  
   The class that inherits from a base class.

4. **What is single inheritance?**  
   One child inherits from one parent.

5. **What is multiple inheritance?**  
   One child inherits from multiple parents.

6. **What is multilevel inheritance?**  
   A chain of inheritance across multiple classes.

7. **What is hierarchical inheritance?**  
   Multiple child classes inherit from the same parent.

8. **What is hybrid inheritance?**  
   A combination of different inheritance structures.

9. **What is super()?**  
   It delegates method lookup to the next class in the MRO.

10. **What is method overriding?**  
    Providing a child-specific implementation of an inherited method.

11. **What is MRO?**  
    The method lookup order used by Python.

12. **Does Python support multiple inheritance?**  
    Yes.

13. **What is the diamond problem?**  
    An inheritance structure where a class can inherit from a common ancestor through multiple paths. Python resolves lookup using MRO.

14. **What is composition?**  
    A design relationship where an object uses another object as a component.

15. **Inheritance vs composition?**  
    Inheritance represents an is-a relationship; composition represents a has-a relationship.

16. **Give a Data Engineering use case.**  
    Different source connector classes can inherit common connection and logging behavior from a base class.

## Revision Challenge

Create a base class `BasePipeline` with a `start()` method. Create `SalesPipeline` and `InventoryPipeline` as child classes. Each child should implement its own `load()` method.

Expected output:

```text
Pipeline started
Sales data loaded
Pipeline started
Inventory data loaded
```

Solution:

```python
class BasePipeline:

    def start(self):
        print("Pipeline started")

class SalesPipeline(BasePipeline):

    def load(self):
        print("Sales data loaded")

class InventoryPipeline(BasePipeline):

    def load(self):
        print("Inventory data loaded")

sales = SalesPipeline()
inventory = InventoryPipeline()

sales.start()
sales.load()

inventory.start()
inventory.load()
```
