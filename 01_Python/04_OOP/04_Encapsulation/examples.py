# ============================================================
# PYTHON ENCAPSULATION
# ============================================================

# Example 01: Public attribute

class Employee:

    def __init__(self, name):
        self.name = name

employee = Employee("Revanth")

print(employee.name)


# Example 02: Protected convention

class Employee:

    def __init__(self, salary):
        self._salary = salary

employee = Employee(30000)

print(employee._salary)


# Example 03: Private-like attribute

class Employee:

    def __init__(self, salary):
        self.__salary = salary

    def display_salary(self):
        print(self.__salary)

employee = Employee(30000)

employee.display_salary()


# Example 04: Name mangling demonstration

class Employee:

    def __init__(self):
        self.__salary = 30000

employee = Employee()

print(employee._Employee__salary)


# Example 05: Getter

class Employee:

    def __init__(self, salary):
        self.__salary = salary

    def get_salary(self):
        return self.__salary

employee = Employee(30000)

print(employee.get_salary())


# Example 06: Setter

class Employee:

    def __init__(self, salary):
        self.__salary = salary

    def set_salary(self, salary):
        if salary < 0:
            raise ValueError("Invalid salary")

        self.__salary = salary

    def get_salary(self):
        return self.__salary

employee = Employee(30000)

employee.set_salary(40000)

print(employee.get_salary())


# Example 07: Property

class Employee:

    def __init__(self, salary):
        self.salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative")

        self._salary = value

employee = Employee(30000)

employee.salary = 45000

print(employee.salary)


# Example 08: Validate batch size

class PipelineConfig:

    def __init__(self, batch_size):
        self.batch_size = batch_size

    @property
    def batch_size(self):
        return self._batch_size

    @batch_size.setter
    def batch_size(self, value):
        if value <= 0:
            raise ValueError("Invalid batch size")

        self._batch_size = value

config = PipelineConfig(1000)

print(config.batch_size)

config.batch_size = 5000

print(config.batch_size)


# Example 09: Bank account balance

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")

        self.__balance += amount

    def get_balance(self):
        return self.__balance

account = BankAccount(1000)

account.deposit(500)

print(account.get_balance())


# Example 10: Validate retry count

class Pipeline:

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

pipeline = Pipeline(3)

print(pipeline.retry_count)
