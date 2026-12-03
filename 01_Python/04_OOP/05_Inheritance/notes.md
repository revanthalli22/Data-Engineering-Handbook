# Python OOP – Inheritance

## 1. What Is Inheritance?

Inheritance allows one class to acquire attributes and methods from another class.

It supports code reuse and helps create relationships between related classes.

Example:

- Parent class: `Employee`
- Child class: `DataEngineer`

A DataEngineer is an Employee, so it can reuse employee behavior.

## 2. Parent and Child Classes

```python
class Employee:

    def display(self):
        print("Employee")

class DataEngineer(Employee):
    pass

employee = DataEngineer()

employee.display()
```

Output:

```text
Employee
```

Here:
- `Employee` is the parent or base class.
- `DataEngineer` is the child or derived class.

## 3. Why Use Inheritance?

1. Reuse existing code.
2. Reduce duplication.
3. Extend existing functionality.
4. Organize related classes.
5. Support method overriding.

## 4. Types of Inheritance

Python supports several inheritance structures:

1. Single inheritance.
2. Multiple inheritance.
3. Multilevel inheritance.
4. Hierarchical inheritance.
5. Hybrid inheritance.

## 5. Single Inheritance

One child class inherits from one parent class.

```python
class Employee:

    def display(self):
        print("Employee")

class DataEngineer(Employee):
    pass

obj = DataEngineer()
obj.display()
```

## 6. Multilevel Inheritance

A class inherits from a child class, forming a chain.

```python
class Company:
    def company_name(self):
        print("GainInsights")

class Employee(Company):
    def employee_name(self):
        print("Revanth")

class DataEngineer(Employee):
    def role(self):
        print("Data Engineer")

obj = DataEngineer()

obj.company_name()
obj.employee_name()
obj.role()
```

## 7. Hierarchical Inheritance

Multiple child classes inherit from one parent class.

```python
class Employee:

    def common_details(self):
        print("Employee details")

class DataEngineer(Employee):
    pass

class Analyst(Employee):
    pass

DataEngineer().common_details()
Analyst().common_details()
```

## 8. Multiple Inheritance

A child class inherits from more than one parent class.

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

## 9. The super() Function

`super()` provides access to methods in the next class in the method resolution order (MRO).

It is commonly used to call a parent class initializer or method.

```python
class Employee:

    def __init__(self, name):
        self.name = name

class DataEngineer(Employee):

    def __init__(self, name, skill):
        super().__init__(name)
        self.skill = skill

employee = DataEngineer("Revanth", "PySpark")

print(employee.name)
print(employee.skill)
```

Output:

```text
Revanth
PySpark
```

## 10. Method Overriding Through Inheritance

A child class can provide its own implementation of an inherited method.

```python
class Employee:

    def display(self):
        print("Employee")

class DataEngineer(Employee):

    def display(self):
        print("Data Engineer")

DataEngineer().display()
```

Output:

```text
Data Engineer
```

## 11. Method Resolution Order (MRO)

MRO determines the order in which Python searches classes for an attribute or method.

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

In multiple inheritance, Python uses C3 linearization to determine MRO.

## 12. Data Engineering Example

```python
class DataSource:

    def connect(self):
        print("Connecting to source")

class PostgreSQLSource(DataSource):

    def extract(self):
        print("Extracting PostgreSQL data")

source = PostgreSQLSource()

source.connect()
source.extract()
```

## 13. Composition vs Inheritance

Inheritance represents an "is-a" relationship.

Composition represents a "has-a" relationship.

Example:

- `DataEngineer` is an `Employee`: inheritance.
- `Pipeline` has a `Logger`: composition.

Composition is often preferable when components should be combined without forming a strict parent-child relationship.

## 14. Interview Questions and Answers

### Q1. What is inheritance?

It is an OOP feature where a child class acquires attributes and methods from a parent class.

### Q2. What is a parent class?

The class whose functionality is inherited.

### Q3. What is a child class?

The class that inherits from another class.

### Q4. What are the types of inheritance?

Single, multiple, multilevel, hierarchical and hybrid.

### Q5. What is single inheritance?

One child class inherits from one parent class.

### Q6. What is multiple inheritance?

One child class inherits from more than one parent class.

### Q7. What is multilevel inheritance?

Inheritance through a chain of classes.

### Q8. What is hierarchical inheritance?

Multiple child classes inherit from the same parent class.

### Q9. What is super()?

It provides a way to delegate to the next class in the MRO, often to reuse parent initialization or behavior.

### Q10. What is method overriding?

A child class provides its own implementation of an inherited method.

### Q11. What is MRO?

Method Resolution Order determines the order in which Python searches classes for attributes and methods.

### Q12. What is composition?

Composition is a design technique where one object contains or uses another object.

### Q13. Why use inheritance in Data Engineering?

It can share common behavior among related data source connectors, processors and pipeline classes.

### Q14. Is multiple inheritance supported in Python?

Yes. Python supports multiple inheritance and uses MRO to resolve method lookup.

## Quick Revision

- Parent class = Base class.
- Child class = Derived class.
- `super()` = Access next class in MRO.
- Overriding = Child replaces inherited method behavior.
- MRO = Method lookup order.
- Inheritance = Is-a relationship.
- Composition = Has-a relationship.
