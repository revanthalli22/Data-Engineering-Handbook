# Python Type Conversion – Complete Reference Notes

## 1. Introduction to Type Conversion

Type conversion means changing a value from one data type into another.

For example, converting:
- String to integer.
- Integer to float.
- Integer to string.
- List to tuple.
- List to set.
- Suitable key-value pairs to dictionary.

Example:

```python
age = "25"

print(type(age))

age = int(age)

print(type(age))
```

Output:

```text
<class 'str'>
<class 'int'>
```

Type conversion is important because data received from files, APIs and databases may not always have the required data type.

## 2. Why Do We Need Type Conversion?

Suppose a CSV file contains:

```text
customer_id,amount
101,2500
102,3500
103,4000
```

When working with raw input, values may be represented as strings.

If we want to calculate the total amount, we need numeric values.

Example:

```python
amount = "2500"

# Convert string to integer
amount = int(amount)

print(amount + 500)
```

Output:

```text
3000
```

Without conversion, incompatible operations can produce errors.

## 3. Types of Type Conversion

Python supports two major types:

1. Implicit type conversion.
2. Explicit type conversion.

### 3.1 Implicit Type Conversion

Implicit conversion happens automatically when Python converts compatible values during an operation.

Example:

```python
a = 10
b = 5.5

result = a + b

print(result)
print(type(result))
```

Output:

```text
15.5
<class 'float'>
```

Explanation:

1. `a` is an integer.
2. `b` is a float.
3. Python promotes the integer to a float for the arithmetic operation.
4. The result is a float.

Another example:

```python
x = 20
y = 2.5

result = x * y

print(result)
```

Output:

```text
50.0
```

Important: Python does not automatically convert every incompatible type.

For example:

```python
result = 10 + "20"
```

This raises a `TypeError`.

### 3.2 Explicit Type Conversion

Explicit conversion means the programmer manually converts a value using a conversion function.

This is also called type casting.

Example:

```python
age = "25"

age = int(age)

print(age)
print(type(age))
```

Output:

```text
25
<class 'int'>
```

## 4. Important Python Conversion Functions

| Function | Purpose |
|---|---|
| `int()` | Convert to integer |
| `float()` | Convert to float |
| `str()` | Convert to string |
| `bool()` | Convert to Boolean |
| `list()` | Create a list from an iterable |
| `tuple()` | Create a tuple from an iterable |
| `set()` | Create a set from an iterable |
| `frozenset()` | Create an immutable set |
| `dict()` | Create a dictionary from suitable key-value pairs |
| `complex()` | Create a complex number |

## 5. Integer Conversion – int()

The `int()` function converts compatible values into integers.

### Example 1: String to integer

```python
value = "100"

number = int(value)

print(number)
print(type(number))
```

Output:

```text
100
<class 'int'>
```

### Example 2: Float to integer

```python
price = 99.99

result = int(price)

print(result)
```

Output:

```text
99
```

Important: `int()` truncates the fractional part. It does not round to the nearest integer.

### Example 3: Boolean to integer

```python
print(int(True))
print(int(False))
```

Output:

```text
1
0
```

### Invalid conversion

```python
number = int("Python")
```

This raises a `ValueError`.

The text `"Python"` does not represent a valid integer.

## 6. Float Conversion – float()

The `float()` function converts compatible values into floating-point numbers.

### Example 1: String to float

```python
value = "250.75"

number = float(value)

print(number)
print(type(number))
```

Output:

```text
250.75
<class 'float'>
```

### Example 2: Integer to float

```python
number = 100

result = float(number)

print(result)
```

Output:

```text
100.0
```

### Example 3: Boolean to float

```python
print(float(True))
print(float(False))
```

Output:

```text
1.0
0.0
```

## 7. String Conversion – str()

The `str()` function converts compatible values into strings.

Example:

```python
age = 25

result = str(age)

print(result)
print(type(result))
```

Output:

```text
25
<class 'str'>
```

### Why do we need str()?

Consider:

```python
age = 25

message = "Age: " + str(age)

print(message)
```

Output:

```text
Age: 25
```

We convert the integer to a string before concatenating it with another string.

## 8. Boolean Conversion – bool()

The `bool()` function converts a value into `True` or `False`.

### Important rules

Values considered false:

- `0`
- `0.0`
- `0j`
- `""`
- `None`
- `[]`
- `()`
- `{}`
- `set()`
- `range(0)`

Non-zero numbers and non-empty strings and collections are generally true.

Example:

```python
print(bool(0))
print(bool(1))
print(bool(""))
print(bool("Python"))
print(bool([]))
print(bool([1, 2]))
print(bool(None))
```

Output:

```text
False
True
False
True
False
True
False
```

Important:

```python
print(bool("False"))
```

Output:

```text
True
```

Why?

Because `"False"` is a non-empty string. Python does not interpret its text as the Boolean value `False`.

## 9. List Conversion – list()

The `list()` function creates a list from an iterable.

Example:

```python
text = "Python"

result = list(text)

print(result)
```

Output:

```text
['P', 'y', 't', 'h', 'o', 'n']
```

Another example:

```python
numbers = (10, 20, 30)

result = list(numbers)

print(result)
```

Output:

```text
[10, 20, 30]
```

## 10. Tuple Conversion – tuple()

The `tuple()` function creates a tuple from an iterable.

Example:

```python
numbers = [10, 20, 30]

result = tuple(numbers)

print(result)
```

Output:

```text
(10, 20, 30)
```

## 11. Set Conversion – set()

The `set()` function creates a set from an iterable.

Sets contain unique elements.

Example:

```python
numbers = [10, 20, 20, 30, 30]

result = set(numbers)

print(result)
```

Output contains:

```text
{10, 20, 30}
```

The display order is not guaranteed.

### Why is set conversion useful?

It is useful for removing duplicate values.

Example:

```python
customer_ids = [101, 102, 102, 103, 103]

unique_ids = set(customer_ids)

print(unique_ids)
```

## 12. Frozenset Conversion – frozenset()

A frozenset creates an immutable set.

Example:

```python
numbers = [10, 20, 30]

result = frozenset(numbers)

print(result)
```

The resulting collection cannot be modified.

## 13. Dictionary Conversion – dict()

The `dict()` function creates a dictionary from suitable key-value pairs.

Example:

```python
data = [
    ("name", "Revanth"),
    ("age", 25)
]

result = dict(data)

print(result)
```

Output:

```text
{'name': 'Revanth', 'age': 25}
```

Another example:

```python
data = [
    ["customer_id", 101],
    ["customer_name", "Revanth"]
]

customer = dict(data)

print(customer)
```

Output:

```text
{'customer_id': 101, 'customer_name': 'Revanth'}
```

## 14. Complex Number Conversion – complex()

The `complex()` function creates a complex number.

Example:

```python
number = complex(2, 3)

print(number)
print(type(number))
```

Output:

```text
(2+3j)
<class 'complex'>
```

## 15. Converting User Input

The `input()` function always returns a string.

Example:

```python
age = input("Enter your age: ")

print(type(age))
```

Even if the user enters `25`, the type is `str`.

To perform calculations:

```python
age = int(input("Enter your age: "))

print("Next year:", age + 1)
```

Input:

```text
25
```

Output:

```text
Next year: 26
```

We will study `input()` in detail in Topic 04.

## 16. Difference Between TypeError and ValueError

Both are common errors during conversion and operations.

### TypeError

A TypeError occurs when an operation or function is applied to an object of an inappropriate type.

Example:

```python
age = 25

result = age + " years"
```

Python cannot directly add an integer and a string.

Correct:

```python
age = 25

result = str(age) + " years"

print(result)
```

### ValueError

A ValueError occurs when the type is acceptable for an operation, but the supplied value is unsuitable.

Example:

```python
number = int("hello")
```

The string is a valid argument type for `int()`, but its content is not a valid integer representation.

## 17. Conversion and Leading Zeros

Consider a customer ID:

```python
customer_id = "00125"
```

If we convert it into an integer:

```python
customer_id = int(customer_id)

print(customer_id)
```

Output:

```text
125
```

The leading zeros disappear.

Therefore, identifiers such as customer IDs, postal codes and account codes should often remain strings when leading zeros are significant.

## 18. Type Conversion in Data Engineering

### Example 1: CSV data

```python
customer_id = "101"
amount = "2500.50"

customer_id = int(customer_id)
amount = float(amount)

print(customer_id)
print(amount)
```

### Example 2: API response

```python
api_response = {
    "customer_id": "101",
    "order_amount": "1500.75"
}

customer_id = int(api_response["customer_id"])
order_amount = float(api_response["order_amount"])

print(customer_id)
print(order_amount)
```

### Example 3: Data cleaning

```python
prices = ["100", "200", "300"]

numeric_prices = []

for price in prices:
    numeric_prices.append(float(price))

print(numeric_prices)
```

Output:

```text
[100.0, 200.0, 300.0]
```

### Example 4: Record count validation

```python
record_count = "5000"

record_count = int(record_count)

if record_count > 0:
    print("Valid record count")
```

### Example 5: Removing duplicate IDs

```python
customer_ids = [101, 102, 102, 103]

unique_customer_ids = set(customer_ids)

print(unique_customer_ids)
```

### Example 6: Data conversion with validation

```python
amount = "2500.50"

try:
    amount = float(amount)
    print("Valid amount:", amount)

except ValueError:
    print("Invalid amount")
```

Exception handling will be explained in a later module.

## 19. Common Mistakes

1. Assuming numeric-looking strings are numbers.
2. Trying to add a string and integer directly.
3. Assuming `int()` rounds decimal values.
4. Assuming `bool("False")` is false.
5. Converting IDs to integers and losing leading zeros.
6. Assuming every string can be converted to a number.
7. Forgetting that `input()` returns a string.
8. Assuming sets preserve the original list order.
9. Ignoring invalid or missing source values.
10. Using the wrong target data type during ETL transformations.

## 20. Important Interview Questions

1. What is type conversion?
2. What is the difference between implicit and explicit conversion?
3. What is type casting?
4. What does `int()` do?
5. What happens when converting `99.99` to an integer?
6. What does `float()` do?
7. What is the purpose of `str()`?
8. What does `bool("False")` return?
9. What are falsy values?
10. What is the difference between TypeError and ValueError?
11. What does `input()` return?
12. How can you convert a tuple into a list?
13. How does set conversion remove duplicates?
14. How do you convert key-value pairs into a dictionary?
15. Why is type conversion important when processing CSV files?
16. Why should customer IDs sometimes remain strings?
17. How would you handle invalid numeric values in a dataset?
18. What is the difference between float and int conversion?

## 21. Quick Revision

| Function | Purpose |
|---|---|
| `int()` | Convert to integer |
| `float()` | Convert to decimal number |
| `str()` | Convert to text |
| `bool()` | Convert to Boolean |
| `list()` | Create a list |
| `tuple()` | Create a tuple |
| `set()` | Create a set |
| `frozenset()` | Create immutable set |
| `dict()` | Create dictionary |
| `complex()` | Create complex number |

**End of Topic 03 – Python Type Conversion**
