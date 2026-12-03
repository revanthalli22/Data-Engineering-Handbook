# Python OOP – Polymorphism

## 1. What Is Polymorphism?

Polymorphism means "many forms".

In OOP, the same interface or operation can behave differently depending on the object or the data type.

Example: Different data sources can expose a method called `extract()`, but each source can implement extraction differently.

## 2. Method Overriding

A child class provides its own implementation of an inherited method.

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

## 3. Polymorphism Through Different Classes

```python
class PostgreSQL:

    def extract(self):
        print("Extracting PostgreSQL data")

class MySQL:

    def extract(self):
        print("Extracting MySQL data")

sources = [PostgreSQL(), MySQL()]

for source in sources:
    source.extract()
```

Output:

```text
Extracting PostgreSQL data
Extracting MySQL data
```

The same method call works with different object types.

## 4. Duck Typing

Duck typing means Python focuses on whether an object supports the required operation rather than requiring it to belong to a specific class.

"If it behaves like the expected object, it can be used."

```python
class PostgreSQL:

    def connect(self):
        print("PostgreSQL connected")

class MySQL:

    def connect(self):
        print("MySQL connected")

def connect_database(database):
    database.connect()

connect_database(PostgreSQL())
connect_database(MySQL())
```

## 5. Operator Overloading

Python lets classes customize the behavior of certain operators using special methods.

Example: `__add__()` controls behavior for `+`.

```python
class Amount:

    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Amount(self.value + other.value)

a = Amount(100)
b = Amount(200)

result = a + b

print(result.value)
```

Output:

```text
300
```

## 6. Method Overloading Concepts

In some programming languages, method overloading means defining multiple methods with the same name but different parameter signatures.

Python does not support traditional signature-based method overloading through multiple same-name definitions. The later definition replaces the earlier one.

Python alternatives include:

- Default arguments.
- `*args`.
- `**kwargs`.
- Type-based dispatch using `functools.singledispatch`.

Example using default arguments:

```python
class Calculator:

    def add(self, a, b=0):
        return a + b

calculator = Calculator()

print(calculator.add(10))
print(calculator.add(10, 20))
```

## 7. Polymorphism With Built-in Functions

The built-in `len()` works with many different types.

```python
print(len("Python"))
print(len([1, 2, 3]))
print(len({"id": 1, "name": "A"}))
```

The same function supports different object types.

## 8. Data Engineering Example

```python
class PostgreSQLSource:

    def extract(self):
        return "PostgreSQL records"

class API_Source:

    def extract(self):
        return "API records"

def run_extraction(source):
    print(source.extract())

run_extraction(PostgreSQLSource())
run_extraction(API_Source())
```

## 9. Benefits of Polymorphism

- Flexible code.
- Reduced conditional logic.
- Easier extension.
- Common interfaces for different implementations.
- Better maintainability.

## 10. Interview Questions and Answers

### Q1. What is polymorphism?

Polymorphism allows the same operation or interface to behave differently for different objects.

### Q2. What is method overriding?

A child class provides its own implementation of an inherited method.

### Q3. What is method overloading?

It is the concept of multiple methods with the same name but different parameter signatures. Python does not implement traditional signature-based method overloading by defining multiple same-name methods.

### Q4. How can Python achieve flexible arguments?

Using default arguments, `*args` and `**kwargs`.

### Q5. What is duck typing?

Python focuses on whether an object supports the required behavior rather than checking its exact class.

### Q6. What is operator overloading?

Customizing operators for user-defined objects using special methods such as `__add__()`.

### Q7. Give an example of polymorphism.

A PostgreSQL connector and a MySQL connector can both expose `extract()`, while each implements its own extraction logic.

### Q8. What is the difference between overriding and overloading?

Overriding replaces inherited behavior in a child class. Overloading refers to using the same method name with different parameter signatures.

### Q9. Does Python support polymorphism?

Yes, through overriding, duck typing, operator overloading and other dynamic language features.

### Q10. How does polymorphism help Data Engineering?

Different sources, sinks and processors can share common method names while implementing their own behavior.

## Quick Revision

- Polymorphism = Many forms.
- Overriding = Child redefines inherited method.
- Duck typing = Behavior-based compatibility.
- Operator overloading = Customize operators.
- Traditional signature overloading = Not directly supported by repeated method definitions in Python.
