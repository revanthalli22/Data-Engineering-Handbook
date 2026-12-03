# Python OOP – Instance, Class and Static Methods

## 1. Types of Methods

Python classes commonly use three method types:

1. Instance methods.
2. Class methods.
3. Static methods.

They differ in what they receive automatically and what kind of data they operate on.

## 2. Instance Methods

An instance method operates on a particular object.

It receives `self` as its first parameter.

```python
class Employee:

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)

employee = Employee("Revanth")
employee.display()
```

Output:

```text
Revanth
```

Use instance methods when working with individual object data.

## 3. Class Methods

A class method operates on the class itself.

It uses the `@classmethod` decorator and receives `cls` as its first parameter.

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

`cls` is a convention referring to the class.

## 4. Updating Class Attributes

```python
class Employee:

    company = "Company A"

    @classmethod
    def change_company(cls, name):
        cls.company = name

Employee.change_company("Company B")

print(Employee.company)
```

Output:

```text
Company B
```

## 5. Static Methods

A static method belongs to a class namespace but does not automatically receive `self` or `cls`.

It uses the `@staticmethod` decorator.

```python
class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(10, 20))
```

Output:

```text
30
```

Use a static method for related utility logic that does not need instance or class state.

## 6. Comparison

| Feature | Instance method | Class method | Static method |
|---|---|---|---|
| Decorator | None | `@classmethod` | `@staticmethod` |
| First parameter | `self` | `cls` | No automatic parameter |
| Access instance data | Yes | Not directly | Not directly |
| Access class data | Yes | Yes | Only through explicit references |
| Typical use | Object behavior | Class-level behavior | Utility logic |

## 7. Using All Three Methods

```python
class Employee:

    company = "GainInsights"

    def __init__(self, name):
        self.name = name

    def display_name(self):
        print(self.name)

    @classmethod
    def display_company(cls):
        print(cls.company)

    @staticmethod
    def welcome():
        print("Welcome")

employee = Employee("Revanth")

employee.display_name()
Employee.display_company()
Employee.welcome()
```

## 8. Class Method as an Alternative Constructor

A class method can provide an alternative way to construct an object.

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

This pattern is often called a factory method.

## 9. Data Engineering Example

```python
class PipelineConfig:

    default_batch_size = 1000

    def __init__(self, source):
        self.source = source

    def display(self):
        print("Source:", self.source)

    @classmethod
    def change_batch_size(cls, size):
        cls.default_batch_size = size

    @staticmethod
    def is_valid_batch_size(size):
        return size > 0

config = PipelineConfig("PostgreSQL")

config.display()

PipelineConfig.change_batch_size(5000)

print(PipelineConfig.default_batch_size)
print(PipelineConfig.is_valid_batch_size(5000))
```

## 10. Interview Questions and Answers

### Q1. What are the three common method types in Python?

Instance methods, class methods and static methods.

### Q2. What is an instance method?

A method that operates on an object and receives `self` automatically.

### Q3. What is a class method?

A method declared with `@classmethod` that receives the class as `cls`.

### Q4. What is a static method?

A method declared with `@staticmethod` that receives neither `self` nor `cls` automatically.

### Q5. What is the purpose of @classmethod?

It defines a method that operates on class-level state or uses the class to construct instances.

### Q6. What is the purpose of @staticmethod?

It defines related utility logic that does not need automatic access to instance or class state.

### Q7. Can a class method modify class attributes?

Yes. It can use `cls.attribute` to update class-level data.

### Q8. Can a static method access instance attributes?

Not automatically. It would need an instance passed explicitly.

### Q9. Can we call a static method using a class name?

Yes.

### Q10. What is an alternative constructor?

A class method that creates and returns an instance using an alternative input format.

### Q11. What is the difference between self and cls?

`self` refers to an instance; `cls` refers to the class.

### Q12. Give a Data Engineering use case.

Use instance methods to process a pipeline instance, class methods to manage shared configuration and static methods for independent validation utilities.

## Quick Revision

- Instance method: object-level operations.
- Class method: class-level operations.
- Static method: related utility operations.
- `self`: current instance.
- `cls`: current class.
