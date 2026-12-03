# Python OOP – Encapsulation

## 1. What Is Encapsulation?

Encapsulation is an OOP concept that combines data and the methods that operate on that data inside a class.

It also provides controlled access to an object's internal state.

Example: A bank account should not allow arbitrary changes to its balance without applying business rules.

## 2. Access Conventions in Python

Python commonly uses three naming conventions.

| Convention | Example | Meaning |
|---|---|---|
| Public | `name` | Intended for normal external access |
| Protected | `_salary` | Intended for internal or subclass use |
| Private-like | `__balance` | Name-mangled to discourage direct access |

Python does not enforce Java-style access modifiers. These are conventions and language mechanisms.

## 3. Public Attributes

Public attributes can be accessed from outside the class.

```python
class Employee:

    def __init__(self, name):
        self.name = name

employee = Employee("Revanth")

print(employee.name)
```

## 4. Protected Convention

A single underscore indicates that an attribute is intended for internal or subclass use.

```python
class Employee:

    def __init__(self):
        self._salary = 30000

employee = Employee()

print(employee._salary)
```

This does not technically prevent outside access.

## 5. Private-Like Attributes

Double leading underscores trigger name mangling.

```python
class Employee:

    def __init__(self):
        self.__salary = 30000

employee = Employee()

print(employee.__salary)
```

The last line raises an `AttributeError` because the attribute name is mangled.

The internal name becomes approximately `_Employee__salary`.

Name mangling discourages accidental access and naming conflicts; it is not a security boundary.

## 6. Getter Methods

A getter method retrieves an attribute value.

```python
class Employee:

    def __init__(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

employee = Employee(30000)

print(employee.get_salary())
```

## 7. Setter Methods

A setter method updates a value after applying validation.

```python
class Employee:

    def __init__(self, salary):
        self.__salary = salary

    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = salary
        else:
            raise ValueError("Salary cannot be negative")

    def get_salary(self):
        return self.__salary

employee = Employee(30000)

employee.set_salary(40000)

print(employee.get_salary())
```

## 8. Using @property

Python provides properties to expose controlled attribute access using attribute syntax.

```python
class Employee:

    def __init__(self, salary):
        self._salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Invalid salary")

        self._salary = value

employee = Employee(30000)

employee.salary = 40000

print(employee.salary)
```

## 9. Why Is Encapsulation Useful?

1. Controlled access to data.
2. Validation before updates.
3. Reduced accidental modification.
4. Easier maintenance.
5. Clear separation between public interface and internal implementation.

## 10. Data Engineering Example

A pipeline configuration can validate batch size before accepting it.

```python
class PipelineConfig:

    def __init__(self, batch_size):
        self.batch_size = batch_size

    @property
    def batch_size(self):
        return self._batch_size

    @batch_size.setter
    def batch_size(self, value):
        if value <= 0:
            raise ValueError("Batch size must be positive")

        self._batch_size = value

config = PipelineConfig(1000)

config.batch_size = 5000

print(config.batch_size)
```

## 11. Interview Questions and Answers

### Q1. What is encapsulation?

It combines data and related methods inside a class and supports controlled access to internal state.

### Q2. What are public attributes?

Attributes intended to be accessed directly from outside the class.

### Q3. What does a single underscore mean?

It indicates a non-public naming convention. It does not enforce access restrictions.

### Q4. What does double underscore mean?

It triggers name mangling to reduce accidental name clashes and discourage direct access.

### Q5. Does Python have strict private variables?

Python does not enforce strict private access in the same way as some other languages. Name mangling is not a security mechanism.

### Q6. What is a getter?

A method or property used to retrieve an attribute.

### Q7. What is a setter?

A method or property setter used to update an attribute, often with validation.

### Q8. What is @property?

A decorator that lets a method be accessed using attribute syntax.

### Q9. What is the advantage of encapsulation?

It protects the integrity of object state by providing a controlled interface for updates.

### Q10. Give a Data Engineering example.

A pipeline configuration class can validate batch size, load mode and retry count before accepting changes.

## Quick Revision

- Encapsulation = Data and related behavior together.
- `_name` = Non-public convention.
- `__name` = Name mangling.
- Getter = Read value.
- Setter = Update value.
- `@property` = Controlled attribute-style access.
