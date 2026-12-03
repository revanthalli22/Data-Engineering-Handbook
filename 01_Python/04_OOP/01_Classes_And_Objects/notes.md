# Python OOP – Classes and Objects

## 1. What is OOP?

OOP stands for Object-Oriented Programming.

It is a programming approach that organizes code using classes and objects.

OOP helps us:
- Organize code.
- Reuse code.
- Represent real-world entities.
- Maintain large applications.
- Separate responsibilities.

## 2. What is a Class?

A class is a blueprint or template used to create objects.

Example: An employee class can define common properties such as employee ID, name, department and methods such as display details.

Syntax:

```python
class ClassName:
    # attributes and methods
    pass
```

## 3. What is an Object?

An object is an instance of a class.

```python
class Employee:
    pass

employee1 = Employee()
employee2 = Employee()
```

Here:
- `Employee` is the class.
- `employee1` and `employee2` are objects.

Both objects are created from the same blueprint, but they are separate instances.

## 4. Attributes

Attributes are variables associated with an object or class.

```python
class Employee:
    name = "Revanth"
    role = "Data Engineer"

employee1 = Employee()

print(employee1.name)
print(employee1.role)
```

Output:

```text
Revanth
Data Engineer
```

These are class attributes because they are defined directly inside the class.

## 5. Instance Attributes

Instance attributes belong to individual objects.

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

Each object has its own `name` attribute.

## 6. Methods

A method is a function defined inside a class.

```python
class Employee:

    def display(self):
        print("Employee details")

employee1 = Employee()

employee1.display()
```

Output:

```text
Employee details
```

## 7. What is self?

`self` refers to the current object.

It allows an instance method to access the attributes and methods of that object.

```python
class Employee:

    def display(self):
        print(self)

employee1 = Employee()
employee1.display()
```

Python automatically passes the calling object as the first argument to an instance method.

`self` is a convention, not a reserved keyword, but it should be used consistently.

## 8. Creating Multiple Objects

```python
class Employee:

    def display(self, name):
        print("Employee:", name)

employee1 = Employee()
employee2 = Employee()

employee1.display("Rahul")
employee2.display("Revanth")
```

## 9. Class Attribute vs Instance Attribute

| Class attribute | Instance attribute |
|---|---|
| Defined in class body | Usually defined through `self` |
| Shared through the class | Belongs to an individual object |
| Common default or configuration | Object-specific data |

## 10. Real-World Data Engineering Example

Consider a pipeline represented by a class.

```python
class DataPipeline:

    def display_pipeline(self, name, source, target):
        print("Pipeline:", name)
        print("Source:", source)
        print("Target:", target)

pipeline1 = DataPipeline()

pipeline1.display_pipeline(
    "Sales_Load",
    "PostgreSQL",
    "Azure SQL"
)
```

Output:

```text
Pipeline: Sales_Load
Source: PostgreSQL
Target: Azure SQL
```

## 11. Interview Questions and Answers

### Q1. What is OOP?

OOP is a programming approach that organizes programs around classes and objects. It supports code reuse, modularity and maintainability.

### Q2. What is a class?

A class is a blueprint that defines the attributes and methods that its objects can have.

### Q3. What is an object?

An object is an instance of a class. It has its own identity and can hold data and use class methods.

### Q4. What is the difference between a class and an object?

A class defines the structure; an object is an actual instance created from that structure.

### Q5. What is self?

`self` refers to the current instance of a class. It is used to access instance attributes and methods.

### Q6. Is self a Python keyword?

No. It is a strong Python naming convention for the first parameter of an instance method.

### Q7. What is an attribute?

An attribute is a variable associated with a class or an object.

### Q8. What is a method?

A method is a function defined inside a class.

### Q9. Can we create multiple objects from one class?

Yes. Each object is a separate instance of the same class.

### Q10. What is the difference between a class attribute and an instance attribute?

A class attribute is defined on the class and is shared unless shadowed. An instance attribute belongs to an individual object.

### Q11. Does creating a class automatically create an object?

No. We create an object by calling the class, for example, `employee = Employee()`.

### Q12. How does OOP help Data Engineering?

We can organize reusable components such as database connections, ETL processors, validation utilities and pipeline configurations into classes.

## Quick Revision

- Class = Blueprint.
- Object = Instance of a class.
- Attribute = Data associated with an object or class.
- Method = Function inside a class.
- `self` = Current instance.
