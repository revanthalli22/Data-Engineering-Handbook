# Python OOP – Abstraction

## 1. What Is Abstraction?

Abstraction means hiding implementation details and exposing only the essential functionality to the user.

Example:

When you use a car, you operate the steering wheel, accelerator and brake. You do not need to understand every internal engine mechanism.

Similarly, in programming, a user can call a method without knowing all its internal implementation details.

## 2. Why Do We Need Abstraction?

1. Hide unnecessary implementation details.
2. Define common rules for child classes.
3. Improve code organization.
4. Make applications easier to maintain.
5. Define a common interface for different implementations.

## 3. Abstract Classes

Python provides the `abc` module to create abstract base classes.

An abstract class can define abstract methods that concrete child classes must implement.

```python
from abc import ABC, abstractmethod

class DataSource(ABC):

    @abstractmethod
    def extract(self):
        pass
```

Here:
- `ABC` is the base class for abstract base classes.
- `@abstractmethod` marks a method as abstract.
- `extract()` declares the required behavior.

## 4. Implementing an Abstract Class

```python
from abc import ABC, abstractmethod

class DataSource(ABC):

    @abstractmethod
    def extract(self):
        pass

class PostgreSQLSource(DataSource):

    def extract(self):
        print("Extracting PostgreSQL data")

source = PostgreSQLSource()

source.extract()
```

Output:

```text
Extracting PostgreSQL data
```

The child class implements the abstract method.

## 5. Cannot Instantiate an Incomplete Abstract Class

```python
from abc import ABC, abstractmethod

class DataSource(ABC):

    @abstractmethod
    def extract(self):
        pass

source = DataSource()
```

This raises a `TypeError` because the abstract method has not been implemented.

## 6. Multiple Abstract Methods

An abstract class can define multiple abstract methods.

```python
from abc import ABC, abstractmethod

class Pipeline(ABC):

    @abstractmethod
    def extract(self):
        pass

    @abstractmethod
    def load(self):
        pass
```

A concrete child class must implement both methods before it can be instantiated.

## 7. Abstract Class With Normal Methods

An abstract class can contain both abstract methods and implemented methods.

```python
from abc import ABC, abstractmethod

class DataPipeline(ABC):

    @abstractmethod
    def extract(self):
        pass

    def start(self):
        print("Pipeline started")
```

The child class inherits the implemented `start()` method and must implement `extract()`.

## 8. Data Engineering Example

```python
from abc import ABC, abstractmethod

class DataSource(ABC):

    @abstractmethod
    def extract(self):
        pass

class PostgreSQLSource(DataSource):

    def extract(self):
        print("Extracting from PostgreSQL")

class APISource(DataSource):

    def extract(self):
        print("Extracting from API")

sources = [
    PostgreSQLSource(),
    APISource()
]

for source in sources:
    source.extract()
```

Output:

```text
Extracting from PostgreSQL
Extracting from API
```

The abstract class defines the required interface, while each source implements its own extraction logic.

## 9. Abstract Class vs Concrete Class

| Abstract class | Concrete class |
|---|---|
| Can contain abstract methods | Implements required abstract methods |
| Cannot be instantiated while abstract methods remain | Can be instantiated |
| Defines a common contract | Provides usable implementation |
| Often used as a base class | Often used for actual objects |

## 10. Abstraction vs Encapsulation

| Abstraction | Encapsulation |
|---|---|
| Hides implementation complexity | Controls access to internal state |
| Focuses on what an object does | Focuses on how data and methods are organized and accessed |
| Uses abstract classes and interfaces concepts | Uses classes, properties and access conventions |

## 11. Python Interfaces

Python does not have a separate interface keyword like some languages.

Common ways to express interface-like behavior include:

- Abstract base classes using `ABC`.
- Abstract methods using `@abstractmethod`.
- Protocols using `typing.Protocol` for structural typing.

## 12. Interview Questions and Answers

### Q1. What is abstraction?

Abstraction hides implementation details and exposes essential functionality.

### Q2. What is an abstract class?

A class used to define a common contract. It may contain abstract and implemented methods.

### Q3. What is ABC?

`ABC` is a helper base class from Python's `abc` module for creating abstract base classes.

### Q4. What is @abstractmethod?

A decorator that marks a method as abstract, requiring concrete subclasses to implement it before instantiation.

### Q5. Can we create an object of an abstract class?

Not while it has unimplemented abstract methods.

### Q6. Can an abstract class contain normal methods?

Yes. It can contain both abstract and concrete methods.

### Q7. Can an abstract class have a constructor?

Yes. An abstract class can define `__init__()` and child classes can initialize the parent part using `super()`.

### Q8. What happens if a child class does not implement an abstract method?

It remains abstract and cannot be instantiated until the required methods are implemented.

### Q9. What is the difference between abstraction and encapsulation?

Abstraction hides implementation complexity. Encapsulation organizes data and behavior and provides controlled access to internal state.

### Q10. Does Python support interfaces?

Python has no separate interface keyword, but abstract base classes and `typing.Protocol` provide interface-like designs.

### Q11. Give a Data Engineering example.

A common abstract `DataSource` can define `extract()`. PostgreSQL, API and file source classes can implement the method differently.

### Q12. What is the advantage of abstraction?

It establishes common contracts, reduces implementation dependency and makes systems easier to extend.

## Quick Revision

- Abstraction = Hide implementation details.
- `ABC` = Abstract base class helper.
- `@abstractmethod` = Declares required behavior.
- Concrete class = Implements required abstract methods.
- `Protocol` = Supports structural interface-like typing.

