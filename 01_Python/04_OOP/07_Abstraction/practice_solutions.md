# Abstraction – Practice Questions and Solutions

## Beginner Questions

### Q1. Create an abstract class with an abstract method.

```python
from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def work(self):
        pass

class Developer(Employee):

    def work(self):
        print("Writing code")

developer = Developer()

developer.work()
```

Output:

```text
Writing code
```

### Q2. Create an abstract DataSource class.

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

### Q3. Create a class with two abstract methods.

```python
from abc import ABC, abstractmethod

class Pipeline(ABC):

    @abstractmethod
    def extract(self):
        pass

    @abstractmethod
    def load(self):
        pass

class SalesPipeline(Pipeline):

    def extract(self):
        print("Extracting data")

    def load(self):
        print("Loading data")

pipeline = SalesPipeline()

pipeline.extract()
pipeline.load()
```

Output:

```text
Extracting data
Loading data
```

### Q4. Create an abstract class with a normal method.

```python
from abc import ABC, abstractmethod

class Pipeline(ABC):

    @abstractmethod
    def run(self):
        pass

    def start(self):
        print("Pipeline started")

class SalesPipeline(Pipeline):

    def run(self):
        print("Pipeline running")

pipeline = SalesPipeline()

pipeline.start()
pipeline.run()
```

Output:

```text
Pipeline started
Pipeline running
```

## Intermediate Questions

### Q5. Create different source implementations.

```python
from abc import ABC, abstractmethod

class DataSource(ABC):

    @abstractmethod
    def extract(self):
        pass

class PostgreSQLSource(DataSource):

    def extract(self):
        return "PostgreSQL data"

class APISource(DataSource):

    def extract(self):
        return "API data"

sources = [PostgreSQLSource(), APISource()]

for source in sources:
    print(source.extract())
```

Output:

```text
PostgreSQL data
API data
```

### Q6. Create a class with an abstract initializer-independent method.

```python
from abc import ABC, abstractmethod

class Validator(ABC):

    @abstractmethod
    def validate(self, record):
        pass

class CustomerValidator(Validator):

    def validate(self, record):
        return "customer_id" in record

validator = CustomerValidator()

print(validator.validate({"customer_id": 101}))
```

Output:

```text
True
```

### Q7. Create an abstract class with a constructor.

```python
from abc import ABC, abstractmethod

class DataSource(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def extract(self):
        pass

class MySQLSource(DataSource):

    def extract(self):
        print("Extracting from", self.name)

source = MySQLSource("MySQL")

source.extract()
```

Output:

```text
Extracting from MySQL
```

## Data Engineering Questions

### Q8. Create an abstract pipeline contract.

```python
from abc import ABC, abstractmethod

class Pipeline(ABC):

    @abstractmethod
    def extract(self):
        pass

    @abstractmethod
    def load(self, records):
        pass

class SalesPipeline(Pipeline):

    def extract(self):
        return [100, 200, 300]

    def load(self, records):
        print("Records loaded:", len(records))

pipeline = SalesPipeline()

records = pipeline.extract()
pipeline.load(records)
```

Output:

```text
Records loaded: 3
```

### Q9. Create an abstract validator.

```python
from abc import ABC, abstractmethod

class Validator(ABC):

    @abstractmethod
    def validate(self, record):
        pass

class CustomerValidator(Validator):

    def validate(self, record):
        return (
            record.get("customer_id") is not None
            and record.get("name") is not None
        )

validator = CustomerValidator()

print(validator.validate({
    "customer_id": 101,
    "name": "Rahul"
}))
```

Output:

```text
True
```

### Q10. Create a common processor interface.

```python
from abc import ABC, abstractmethod

class Processor(ABC):

    @abstractmethod
    def process(self, records):
        pass

class UppercaseProcessor(Processor):

    def process(self, records):
        return [record.upper() for record in records]

processor = UppercaseProcessor()

print(processor.process(["rahul", "revanth"]))
```

Output:

```text
['RAHUL', 'REVANTH']
```

## Interview Questions and Answers

1. **What is abstraction?**  
   Hiding implementation details and exposing essential functionality.

2. **What is an abstract class?**  
   A class that defines a common contract and may contain abstract methods.

3. **What is ABC?**  
   A helper base class from the `abc` module.

4. **What is @abstractmethod?**  
   A decorator that marks a method as abstract.

5. **Can an abstract class be instantiated?**  
   Not while it contains unimplemented abstract methods.

6. **Can an abstract class contain normal methods?**  
   Yes.

7. **Can an abstract class have a constructor?**  
   Yes.

8. **What happens if a child class does not implement all abstract methods?**  
   It remains abstract and cannot be instantiated.

9. **What is the difference between abstraction and encapsulation?**  
   Abstraction hides implementation complexity; encapsulation controls access to internal state.

10. **Does Python support interfaces?**  
    Python does not have a separate interface keyword. ABCs and Protocols provide interface-like designs.

11. **What is a concrete class?**  
    A class that has implemented all required abstract methods and can be instantiated.

12. **Why use abstraction in Data Engineering?**  
    It defines common contracts for data sources, pipeline processors and validation components.

## Revision Challenge

Create an abstract `DataSource` class with:
- `extract()` as an abstract method.
- `get_source_name()` as a normal method.

Create two child classes:
- `PostgreSQLSource`
- `APISource`

Expected output:

```text
Source: PostgreSQL
Extracting PostgreSQL records
Source: API
Extracting API records
```

Solution:

```python
from abc import ABC, abstractmethod

class DataSource(ABC):

    def __init__(self, source_name):
        self.source_name = source_name

    def get_source_name(self):
        return self.source_name

    @abstractmethod
    def extract(self):
        pass

class PostgreSQLSource(DataSource):

    def extract(self):
        print("Extracting PostgreSQL records")

class APISource(DataSource):

    def extract(self):
        print("Extracting API records")

sources = [
    PostgreSQLSource("PostgreSQL"),
    APISource("API")
]

for source in sources:
    print("Source:", source.get_source_name())
    source.extract()
```
