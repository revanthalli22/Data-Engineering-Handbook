# Functions – Practice Solutions

## Q1. Create a function to add two numbers.

```python
def add(a, b):
    return a + b

print(add(10, 20))
```
Output: `30`

## Q2. Create a function to check even numbers.

```python
def is_even(n):
    return n % 2 == 0

print(is_even(8))
```
Output: `True`

## Q3. Calculate factorial using a function.

```python
def factorial(n):
    if n < 0:
        raise ValueError("Negative input")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print(factorial(5))
```
Output: `120`

## Q4. Create a prime-check function.

```python
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True

print(is_prime(13))
```
Output: `True`

## Q5. Create a palindrome function.

```python
def palindrome(text):
    return text == text[::-1]

print(palindrome("level"))
```
Output: `True`

## Q6. Return the maximum value.

```python
def find_max(values):
    if not values:
        raise ValueError("Empty input")

    largest = values[0]
    for value in values:
        if value > largest:
            largest = value

    return largest

print(find_max([10, 30, 20]))
```
Output: `30`

## Q7. Create a function to remove duplicates.

```python
def remove_duplicates(values):
    return list(dict.fromkeys(values))

print(remove_duplicates([1, 2, 1, 3]))
```
Output: `[1, 2, 3]`

## Q8. Return multiple values.

```python
def calculate(a, b):
    return a + b, a * b

print(calculate(5, 3))
```
Output: `(8, 15)`

## Q9. Demonstrate *args.

```python
def total(*values):
    return sum(values)

print(total(10, 20, 30))
```
Output: `60`

## Q10. Demonstrate **kwargs.

```python
def details(**values):
    return values

print(details(name="Ravi", city="Chennai"))
```
Output: `{'name': 'Ravi', 'city': 'Chennai'}`

## Q11. Validate a customer record.

```python
def validate(record):
    return all(
        key in record and record[key] is not None
        for key in ["id", "name"]
    )

print(validate({"id": 101, "name": "Ravi"}))
```
Output: `True`

## Q12. Separate valid and invalid records.

```python
def separate(records):
    valid = [r for r in records if r.get("id") is not None]
    invalid = [r for r in records if r.get("id") is None]
    return valid, invalid

print(separate([{"id": 1}, {"id": None}]))
```
Output:
```text
([{'id': 1}], [{'id': None}])
```

## Q13. Calculate success percentage.

```python
def percentage(success, total):
    return 0 if total == 0 else success / total * 100

print(percentage(75, 100))
```
Output: `75.0`

## Q14. Create a reusable order transformation.

```python
def transform(order):
    result = order.copy()
    result["total"] = result["quantity"] * result["price"]
    return result

print(transform({"quantity": 2, "price": 100}))
```
Output:
```text
{'quantity': 2, 'price': 100, 'total': 200}
```

## Q15. Explain recursion.

**Answer:** Recursion is a technique in which a function calls itself. A base case is required to stop recursive calls.
