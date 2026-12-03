# Python OOP – Constructors

## 1. What Is a Constructor?

A constructor is the initialization mechanism used when creating an object.

In Python, `__init__()` is the initializer method commonly used to assign initial values to an object.

## 2. Syntax

```python
class Employee:

    def __init__(self):
        print("Object initialized")

employee1 = Employee()
```

Output:

```text
Object initialized
```

Python automatically calls `__init__()` during normal object construction.

## 3. Constructor With Parameters

```python
class Employee:

    def __init__(self, name, role):
        self.name = name
        self.role = role

employee1 = Employee("Revanth", "Data Engineer")

print(employee1.name)
print(employee1.role)
```

Output:

```text
Revanth
Data Engineer
```

## 4. Understanding self.name = name

- `self.name` is an instance attribute.
- `name` is the parameter passed to the initializer.

The assignment stores the supplied value on the new object.

## 5. Constructor With Default Values

```python
class Employee:

    def __init__(self, name, role="Data Engineer"):
        self.name = name
        self.role = role

employee1 = Employee("Revanth")

print(employee1.name)
print(employee1.role)
```

## 6. Multiple Objects

```python
class Employee:

    def __init__(self, name):
        self.name = name

employee1 = Employee("Rahul")
employee2 = Employee("Revanth")

print(employee1.name)
print(employee2.name)
```

Each object receives its own instance data.

## 7. Constructor and Validation

```python
class Employee:

    def __init__(self, salary):
        if salary < 0:
            raise ValueError("Salary cannot be negative")

        self.salary = salary
```

Validation during initialization can prevent objects from being created with invalid initial values.

## 8. Constructor vs Normal Method

| Constructor / initializer | Normal method |
|---|---|
| `__init__()` | User-defined method |
| Called automatically during normal construction | Called explicitly |
| Initializes an object | Performs a task |
| Conventionally named `__init__` | Can have meaningful custom name |

Strictly, `__new__()` creates the object and `__init__()` initializes it.

## 9. Data Engineering Example

```python
class DataPipeline:

    def __init__(self, source, target, load_type="incremental"):
        self.source = source
        self.target = target
        self.load_type = load_type

    def display(self):
        print(self.source, self.target, self.load_type)

pipeline = DataPipeline("PostgreSQL", "Azure SQL")

pipeline.display()
```

## 10. Interview Questions and Answers

### Q1. What is a constructor?

It is commonly used to describe the initialization process of an object. In Python, `__init__()` initializes an already-created instance.

### Q2. What is `__init__()`?

It is a special instance initialization method that Python calls during normal object construction.

### Q3. Is `__init__()` called automatically?

Yes, during normal construction using the class call.

### Q4. Is `__init__()` the same as `__new__()`?

No. `__new__()` creates and returns the instance. `__init__()` initializes that instance.

### Q5. Can a constructor accept parameters?

Yes. Parameters can be used to initialize instance attributes.

### Q6. Can we define default values in `__init__()`?

Yes. Default parameters allow callers to omit optional values.

### Q7. Can a class have multiple `__init__()` definitions?

A class body can contain only one effective definition with that name; a later definition replaces an earlier one. Use default arguments or other techniques for alternative construction patterns.

### Q8. What happens if we do not define `__init__()`?

Python uses the inherited initializer, ultimately from `object`, if none is overridden.

### Q9. Can `__init__()` return a value?

It must return `None`. Returning another value causes a `TypeError`.

### Q10. Why use constructors in ETL applications?

They initialize source connections, target configuration, batch sizes and processing settings for pipeline objects.

## Quick Revision

- `__init__()` initializes an instance.
- `self` refers to the instance.
- Default arguments make parameters optional.
- `__new__()` creates the instance.
