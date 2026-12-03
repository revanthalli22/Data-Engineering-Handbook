# ============================================================
# PYTHON ABSTRACTION
# ============================================================

from abc import ABC, abstractmethod


# Example 01: Basic abstract class

class DataSource(ABC):

    @abstractmethod
    def extract(self):
        pass


# Example 02: Implement an abstract method

class PostgreSQLSource(DataSource):

    def extract(self):
        print("Extracting PostgreSQL data")

source = PostgreSQLSource()

source.extract()


# Example 03: Multiple abstract methods

class Pipeline(ABC):

    @abstractmethod
    def extract(self):
        pass

    @abstractmethod
    def load(self):
        pass

class SalesPipeline(Pipeline):

    def extract(self):
        print("Extracting sales data")

    def load(self):
        print("Loading sales data")

pipeline = SalesPipeline()

pipeline.extract()
pipeline.load()


# Example 04: Abstract class with normal method

class DataPipeline(ABC):

    @abstractmethod
    def extract(self):
        pass

    def start(self):
        print("Pipeline started")

class CustomerPipeline(DataPipeline):

    def extract(self):
        print("Customer data extracted")

pipeline = CustomerPipeline()

pipeline.start()
pipeline.extract()


# Example 05: Different data sources

class DataSource(ABC):

    @abstractmethod
    def extract(self):
        pass

class PostgreSQLSource(DataSource):

    def extract(self):
        print("PostgreSQL extraction")

class APISource(DataSource):

    def extract(self):
        print("API extraction")

sources = [
    PostgreSQLSource(),
    APISource()
]

for source in sources:
    source.extract()


# Example 06: Abstract class with constructor

class DataSource(ABC):

    def __init__(self, source_name):
        self.source_name = source_name

    @abstractmethod
    def extract(self):
        pass

class MySQLSource(DataSource):

    def extract(self):
        print("Extracting from", self.source_name)

source = MySQLSource("MySQL")

source.extract()


# Example 07: Abstract validation contract

class Validator(ABC):

    @abstractmethod
    def validate(self, record):
        pass

class CustomerValidator(Validator):

    def validate(self, record):
        return "customer_id" in record

class OrderValidator(Validator):

    def validate(self, record):
        return "order_id" in record

customer_validator = CustomerValidator()
order_validator = OrderValidator()

print(customer_validator.validate({"customer_id": 101}))
print(order_validator.validate({"order_id": 501}))


# Example 08: Common extraction and load interface

class Pipeline(ABC):

    @abstractmethod
    def extract(self):
        pass

    @abstractmethod
    def load(self, records):
        pass

class SalesPipeline(Pipeline):

    def extract(self):
        return [1000, 2000, 3000]

    def load(self, records):
        print("Loaded records:", len(records))
        print("Total sales:", sum(records))

pipeline = SalesPipeline()

records = pipeline.extract()
pipeline.load(records)


# Example 09: Reusable abstract processor

class BaseProcessor(ABC):

    @abstractmethod
    def process(self, records):
        pass

class UppercaseProcessor(BaseProcessor):

    def process(self, records):
        return [record.upper() for record in records]

processor = UppercaseProcessor()

print(processor.process(["rahul", "revanth"]))


# Example 10: Common pipeline contract

class BasePipeline(ABC):

    def start(self):
        print("Pipeline started")

    @abstractmethod
    def run(self):
        pass

class InventoryPipeline(BasePipeline):

    def run(self):
        print("Inventory data processed")

pipeline = InventoryPipeline()

pipeline.start()
pipeline.run()
