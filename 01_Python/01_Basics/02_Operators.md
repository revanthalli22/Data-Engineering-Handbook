# Python Operators – Complete Reference Notes

## 1. Introduction to Operators

Operators are special symbols or keywords used to perform operations on values and variables.

Example:

```python
a = 10
b = 5

result = a + b

print(result)
```

Output:

```text
15
```

Terminology:
- Operator: Symbol that performs an operation.
- Operand: Value or variable on which the operation is performed.
- Expression: Combination of values, variables and operators.
- Result: Value produced after evaluating an expression.

Here:
- `a` and `b` are operands.
- `+` is the operator.
- `a + b` is an expression.
- `15` is the result.

## 2. Types of Python Operators

Python has seven main operator categories:

1. Arithmetic operators.
2. Comparison operators.
3. Assignment operators.
4. Logical operators.
5. Bitwise operators.
6. Membership operators.
7. Identity operators.

---

## 3. Arithmetic Operators

Arithmetic operators perform mathematical calculations.

| Operator | Name | Example | Result |
|---|---|---|---|
| `+` | Addition | `10 + 5` | 15 |
| `-` | Subtraction | `10 - 5` | 5 |
| `*` | Multiplication | `10 * 5` | 50 |
| `/` | Division | `10 / 5` | 2.0 |
| `//` | Floor division | `11 // 5` | 2 |
| `%` | Modulus | `11 % 5` | 1 |
| `**` | Exponentiation | `2 ** 3` | 8 |

### Addition

```python
a = 10
b = 5

print(a + b)
```

Output: `15`

### Subtraction

```python
print(10 - 5)
```

Output: `5`

### Multiplication

```python
print(10 * 5)
```

Output: `50`

### Division

```python
print(10 / 2)
```

Output: `5.0`

The `/` operator returns a floating-point result.

### Floor division

```python
print(11 // 3)
```

Output: `3`

Floor division rounds the mathematical quotient down to the nearest integer value.

For negative values:

```python
print(-11 // 3)
```

Output: `-4`

### Modulus

```python
print(11 % 3)
```

Output: `2`

Modulus returns the remainder.

### Exponentiation

```python
print(2 ** 4)
```

Output: `16`

This means 2 raised to the power of 4.

## 4. Comparison Operators

Comparison operators compare two values and return Boolean results.

| Operator | Meaning | Example |
|---|---|---|
| `==` | Equal to | `10 == 10` |
| `!=` | Not equal to | `10 != 5` |
| `>` | Greater than | `10 > 5` |
| `<` | Less than | `5 < 10` |
| `>=` | Greater than or equal to | `10 >= 10` |
| `<=` | Less than or equal to | `5 <= 10` |

Example:

```python
a = 10
b = 5

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)
```

Output:

```text
False
True
True
False
True
False
```

### Chained comparisons

Python allows multiple comparisons in one expression.

```python
age = 25

print(18 <= age <= 60)
```

Output: `True`

This is equivalent to checking both conditions with `and`.

### Real-world application

```python
expected_records = 10000
loaded_records = 10000

print(loaded_records == expected_records)
```

Output: `True`

This checks whether the expected number of records has been loaded.

## 5. Assignment Operators

Assignment operators assign values to variables or update existing values.

| Operator | Example | Equivalent expression |
|---|---|---|
| `=` | `x = 10` | Assign 10 |
| `+=` | `x += 5` | `x = x + 5` |
| `-=` | `x -= 5` | `x = x - 5` |
| `*=` | `x *= 2` | `x = x * 2` |
| `/=` | `x /= 2` | `x = x / 2` |
| `//=` | `x //= 2` | `x = x // 2` |
| `%=` | `x %= 3` | `x = x % 3` |
| `**=` | `x **= 2` | `x = x ** 2` |

Example:

```python
records = 1000

records += 500
print(records)

records -= 200
print(records)

records *= 2
print(records)
```

Output:

```text
1500
1300
2600
```

Important: Assignment (`=`) and equality comparison (`==`) are different operations.

## 6. Logical Operators

Logical operators combine or reverse conditions.

Python provides three logical operators:

- `and`
- `or`
- `not`

### AND

Returns `True` only if both conditions are true.

```python
age = 25
experience = 2

print(age >= 18 and experience >= 2)
```

Output: `True`

### OR

Returns `True` if at least one condition is true.

```python
pipeline_status = "Completed"

print(
    pipeline_status == "Success"
    or pipeline_status == "Completed"
)
```

Output: `True`

### NOT

Reverses the Boolean result.

```python
is_failed = False

print(not is_failed)
```

Output: `True`

### Truth table

| A | B | A and B | A or B |
|---|---|---|---|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

For `not`:

| A | not A |
|---|---|
| True | False |
| False | True |

## 7. Bitwise Operators

Bitwise operators operate on the binary representation of integers.

Binary numbers use only `0` and `1`.

Example:

```text
5 = 0101
3 = 0011
```

| Operator | Name | Purpose |
|---|---|---|
| `&` | AND | Sets a bit when both bits are 1 |
| `|` | OR | Sets a bit when either bit is 1 |
| `^` | XOR | Sets a bit when the bits differ |
| `~` | NOT | Inverts bits |
| `<<` | Left shift | Shifts bits left |
| `>>` | Right shift | Shifts bits right |

Example:

```python
a = 5
b = 3

print(a & b)
print(a | b)
print(a ^ b)
print(~a)
print(a << 1)
print(a >> 1)
```

Output:

```text
1
7
6
-6
10
2
```

Explanation:

```text
5  = 0101
3  = 0011

AND = 0001 = 1
OR  = 0111 = 7
XOR = 0110 = 6
```

For Python integers, bitwise NOT follows:

```text
~x = -(x + 1)
```

Bitwise operations are useful in binary data processing, flags and low-level programming. They are less common in ordinary ETL scripts.

## 8. Membership Operators

Membership operators check whether a value exists inside a collection or sequence.

Python provides:
- `in`
- `not in`

Example:

```python
tables = ["customers", "orders", "products"]

print("customers" in tables)
print("employees" in tables)
print("employees" not in tables)
```

Output:

```text
True
False
True
```

### Membership in a string

```python
text = "Data Engineering"

print("Data" in text)
print("Python" in text)
```

Output:

```text
True
False
```

### Membership in a dictionary

For dictionaries, membership checks keys by default.

```python
employee = {
    "name": "Revanth",
    "age": 25
}

print("name" in employee)
print("Revanth" in employee)
print("Revanth" in employee.values())
```

Output:

```text
True
False
True
```

### Data Engineering application

```python
required_columns = ["customer_id", "name", "email"]

actual_columns = [
    "customer_id",
    "name",
    "email",
    "city"
]

for column in required_columns:
    if column not in actual_columns:
        print("Missing column:", column)
```

No missing-column message is printed because all required columns exist.

## 9. Identity Operators

Identity operators check whether two variables refer to the same object.

Python provides:
- `is`
- `is not`

Example:

```python
a = None
b = None

print(a is b)
print(a is not b)
```

Output:

```text
True
False
```

### Difference between `==` and `is`

`==` compares values for equality.

`is` checks whether two references point to the same object.

Example:

```python
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)
print(a is b)
```

Output:

```text
True
False
```

Both lists contain the same values but are separate objects.

### Correct use of `is`

Use `is` for checking singleton values such as `None`.

```python
result = None

if result is None:
    print("No data available")
```

Do not use `is` as a replacement for ordinary value equality.

## 10. Operator Precedence

Operator precedence determines the order in which Python evaluates operators.

Example:

```python
result = 10 + 5 * 2

print(result)
```

Output:

```text
20
```

Multiplication occurs before addition.

### Common precedence order

From higher to lower:

1. Parentheses `()`.
2. Exponentiation `**`.
3. Unary operators.
4. Multiplication, division, floor division and modulus.
5. Addition and subtraction.
6. Comparisons, membership and identity.
7. `not`.
8. `and`.
9. `or`.

Example:

```python
result1 = 10 + 5 * 2
result2 = (10 + 5) * 2

print(result1)
print(result2)
```

Output:

```text
20
30
```

Use parentheses to make expressions clearer.

## 11. Short-Circuit Evaluation

Short-circuit evaluation means Python stops evaluating a logical expression when the result is already determined.

Example:

```python
age = 20

result = age >= 18 or 10 / 0 > 1

print(result)
```

Output:

```text
True
```

The second condition is not evaluated because the first condition is already true.

For `and`, when the first condition is false, Python can stop because the complete result cannot become true.

Important: `and` and `or` return operands in many cases, not necessarily only Boolean values.

Example:

```python
print(0 or 100)
print(10 and 20)
```

Output:

```text
100
20
```

## 12. Real-World Data Engineering Applications

### Application 1: Record validation

```python
expected_records = 10000
loaded_records = 10000

if loaded_records == expected_records:
    print("Record validation successful")
```

### Application 2: Failed record calculation

```python
extracted_records = 50000
loaded_records = 48000

failed_records = extracted_records - loaded_records

print("Failed Records:", failed_records)
```

### Application 3: Pipeline status validation

```python
pipeline_status = "Success"

if pipeline_status == "Success":
    print("Pipeline completed successfully")
```

### Application 4: Data quality validation

```python
customer_id = 101
customer_name = "Revanth"

if customer_id > 0 and customer_name != "":
    print("Valid customer record")
```

### Application 5: Schema validation

```python
required_columns = ["customer_id", "name", "email"]

actual_columns = ["customer_id", "name", "email", "city"]

missing_columns = []

for column in required_columns:
    if column not in actual_columns:
        missing_columns.append(column)

print("Missing columns:", missing_columns)
```

Output:

```text
Missing columns: []
```

### Application 6: Checking whether a pipeline is complete

```python
pipeline_status = "Completed"

if pipeline_status == "Completed" or pipeline_status == "Success":
    print("Pipeline execution finished")
else:
    print("Pipeline requires attention")
```

## 13. Common Mistakes

1. Using `=` instead of `==` for comparison.
2. Confusing `/` with `//`.
3. Forgetting that `/` returns a float.
4. Confusing `%` with division.
5. Using `is` instead of `==` for comparing ordinary values.
6. Forgetting logical operator precedence.
7. Using `and` when `or` is required.
8. Assuming `and` and `or` always return Boolean values.
9. Forgetting that membership in a dictionary checks keys by default.
10. Ignoring short-circuit evaluation.

## 14. Important Interview Questions

1. What are operators in Python?
2. Explain all seven types of Python operators.
3. What is the difference between `/` and `//`?
4. What is the difference between `%` and `**`?
5. What is the difference between `=` and `==`?
6. Explain comparison operators.
7. What are logical operators?
8. Explain `and`, `or` and `not`.
9. What is the difference between `is` and `==`?
10. What are membership operators?
11. What happens when using `in` with a dictionary?
12. What are bitwise operators?
13. What is operator precedence?
14. What is short-circuit evaluation?
15. How would you validate extracted and loaded record counts?
16. How would you identify missing columns?
17. How do operators help in data quality validation?

## 15. Quick Revision

| Operator category | Main operators |
|---|---|
| Arithmetic | `+ - * / // % **` |
| Comparison | `== != > < >= <=` |
| Assignment | `= += -= *= /= //= %= **=` |
| Logical | `and or not` |
| Bitwise | `& \| ^ ~ << >>` |
| Membership | `in`, `not in` |
| Identity | `is`, `is not` |

**End of Topic 02 – Python Operators**
