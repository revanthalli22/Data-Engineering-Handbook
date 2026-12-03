# Encapsulation – Practice Questions and Solutions

## Beginner Questions

### Q1. Create a class with a public attribute.

```python
class Employee:

    def __init__(self, name):
        self.name = name

employee = Employee("Revanth")

print(employee.name)
```

Output:

```text
Revanth
```

### Q2. Create a protected-style attribute.

```python
class Employee:

    def __init__(self):
        self._salary = 30000

employee = Employee()

print(employee._salary)
```

Output:

```text
30000
```

### Q3. Create a private-like attribute and display it through a method.

```python
class Employee:

    def __init__(self):
        self.__salary = 30000

    def display(self):
        print(self.__salary)

employee = Employee()

employee.display()
```

Output:

```text
30000
```

### Q4. Create a getter method.

```python
class Employee:

    def __init__(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

employee = Employee(40000)

print(employee.get_salary())
```

Output:

```text
40000
```

### Q5. Create a setter method with validation.

```python
class Employee:

    def __init__(self, salary):
        self.__salary = salary

    def set_salary(self, value):
        if value < 0:
            raise ValueError("Invalid salary")

        self.__salary = value

    def get_salary(self):
        return self.__salary

employee = Employee(30000)

employee.set_salary(50000)

print(employee.get_salary())
```

Output:

```text
50000
```

## Intermediate Questions

### Q6. Use @property to validate salary.

```python
class Employee:

    def __init__(self, salary):
        self.salary = salary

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

Output:

```text
40000
```

### Q7. Create a bank account with deposit validation.

```python
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid deposit")

        self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount(1000)

account.deposit(500)

print(account.get_balance())
```

Output:

```text
1500
```

### Q8. Validate pipeline batch size.

```python
class Pipeline:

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

pipeline = Pipeline(2000)

print(pipeline.batch_size)
```

Output:

```text
2000
```

## Data Engineering Questions

### Q9. Create a class that validates retry count.

```python
class PipelineConfig:

    def __init__(self, retry_count):
        self.retry_count = retry_count

    @property
    def retry_count(self):
        return self._retry_count

    @retry_count.setter
    def retry_count(self, value):
        if value < 0:
            raise ValueError("Retry count cannot be negative")

        self._retry_count = value

config = PipelineConfig(3)

print(config.retry_count)
```

Output:

```text
3
```

### Q10. Create a data quality class with a controlled record count.

```python
class DataQuality:

    def __init__(self, count):
        self.count = count

    @property
    def count(self):
        return self._count

    @count.setter
    def count(self, value):
        if value < 0:
            raise ValueError("Count cannot be negative")

        self._count = value

quality = DataQuality(1000)

print(quality.count)
```

Output:

```text
1000
```

## Interview Questions and Answers

1. **What is encapsulation?**  
   Combining data and related methods in a class and controlling access to the object's internal state.

2. **What is a public attribute?**  
   An attribute intended for direct external access.

3. **What does `_name` mean?**  
   It indicates that an attribute is intended for internal use, but access is not blocked.

4. **What does `__name` mean?**  
   It triggers name mangling, which helps avoid accidental name clashes.

5. **Does Python enforce private access?**  
   No. Python relies on conventions and mechanisms such as name mangling rather than strict private access controls.

6. **What is a getter?**  
   A method or property used to read an attribute.

7. **What is a setter?**  
   A method or property setter used to update an attribute.

8. **What is @property?**  
   A decorator that allows controlled methods to be accessed like attributes.

9. **Why use encapsulation?**  
   To validate changes, protect object state from accidental modification and provide a stable interface.

10. **What is name mangling?**  
    Python transforms a double-leading-underscore attribute name to include the class name.

11. **Is name mangling security?**  
    No. It is primarily a naming mechanism.

12. **Give a Data Engineering example.**  
    Validate batch size, retry count and load configuration before a pipeline accepts updates.

## Revision Challenge

Create a pipeline configuration class with:

- A private-like batch size.
- A getter through `@property`.
- A setter that rejects zero or negative values.

Expected output:

```text
1000
5000
```

Solution:

```python
class PipelineConfig:

    def __init__(self, batch_size):
        self.batch_size = batch_size

    @property
    def batch_size(self):
        return self.__batch_size

    @batch_size.setter
    def batch_size(self, value):
        if value <= 0:
            raise ValueError("Batch size must be positive")

        self.__batch_size = value

config = PipelineConfig(1000)

print(config.batch_size)

config.batch_size = 5000

print(config.batch_size)
```
