# ============================================================
# PYTHON EXCEPTION HANDLING - RAISE AND CUSTOM EXCEPTIONS
# ============================================================


# Example 01: Raise ValueError

try:
    age = 15

    if age < 18:
        raise ValueError("Age must be at least 18")

except ValueError as error:
    print(error)


# Example 02: Raise TypeError

try:
    amount = "100"

    if not isinstance(amount, (int, float)):
        raise TypeError("Amount must be numeric")

except TypeError as error:
    print(error)


# Example 03: Raise exception inside a function

def validate_amount(amount):

    if amount < 0:
        raise ValueError("Amount cannot be negative")

    return True


print(validate_amount(100))


# Example 04: Handle raised exception

try:
    validate_amount(-100)

except ValueError as error:
    print(error)


# Example 05: Create a basic custom exception

class InvalidAgeError(Exception):
    pass


try:
    age = 15

    if age < 18:
        raise InvalidAgeError("Invalid age")

except InvalidAgeError as error:
    print(error)


# Example 06: Custom exception for data records

class InvalidRecordError(Exception):
    pass


def validate_record(record):

    if "id" not in record:
        raise InvalidRecordError("Record ID is missing")

    return True


try:
    validate_record({"name": "Rahul"})

except InvalidRecordError as error:
    print(error)


# Example 07: Multiple custom exceptions

class MissingColumnError(Exception):
    pass


class InvalidAmountError(Exception):
    pass


try:
    raise MissingColumnError("customer_id column missing")

except MissingColumnError as error:
    print(error)


# Example 08: Custom exception with attributes

class InvalidRecordError(Exception):

    def __init__(self, record_id, message):
        self.record_id = record_id
        super().__init__(message)


try:
    raise InvalidRecordError(101, "Invalid customer record")

except InvalidRecordError as error:
    print("Record ID:", error.record_id)
    print("Error:", error)


# Example 09: Re-raise an exception

try:
    number = int("abc")

except ValueError:
    print("Conversion failed")
    raise


# Example 10: Exception chaining

try:
    number = int("abc")

except ValueError as error:
    try:
        raise RuntimeError("Data conversion failed") from error

    except RuntimeError as new_error:
        print(new_error)
        print("Original error:", type(new_error.__cause__).__name__)


# Example 11: Validate positive sales amount

class InvalidSalesAmountError(Exception):
    pass


def validate_sales(amount):

    if amount <= 0:
        raise InvalidSalesAmountError(
            "Sales amount must be positive"
        )

    return "Valid sales amount"


try:
    print(validate_sales(500))

except InvalidSalesAmountError as error:
    print(error)


# Example 12: Validate required fields

class MissingRequiredFieldError(Exception):
    pass


def validate_customer(record):

    required_fields = ["customer_id", "name"]

    for field in required_fields:

        if field not in record:
            raise MissingRequiredFieldError(
                f"Missing field: {field}"
            )

    return True


try:
    validate_customer({"name": "Rahul"})

except MissingRequiredFieldError as error:
    print(error)


# Example 13: Validate a batch of records

class InvalidRecordError(Exception):
    pass


records = [
    {"id": 101, "amount": 1000},
    {"id": 102, "amount": -500},
    {"id": 103, "amount": 2000}
]

for record in records:

    try:

        if record["amount"] < 0:
            raise InvalidRecordError(
                f"Negative amount for ID {record['id']}"
            )

        print("Valid:", record["id"])

    except InvalidRecordError as error:
        print(error)


# Example 14: Custom configuration exception

class InvalidConfigurationError(Exception):
    pass


config = {
    "batch_size": 0
}

try:

    if config["batch_size"] <= 0:
        raise InvalidConfigurationError(
            "Batch size must be greater than zero"
        )

except InvalidConfigurationError as error:
    print(error)


# Example 15: Validate source records before loading

class DataQualityError(Exception):
    pass


def validate_and_load(record):

    if record.get("customer_id") is None:
        raise DataQualityError("Customer ID is required")

    print("Loaded customer:", record["customer_id"])


try:
    validate_and_load({"customer_id": 101})

except DataQualityError as error:
    print(error)
