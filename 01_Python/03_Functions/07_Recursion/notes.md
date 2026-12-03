# Python Recursion

## 1. What Is Recursion?

Recursion is a programming technique in which a function calls itself to solve a smaller version of the same problem.

A recursive function must have:

1. A base case.
2. A recursive case.

## 2. Basic Recursion Example

```python
def countdown(number):
    if number == 0:
        print("Done")
        return

    print(number)
    countdown(number - 1)

countdown(3)
```

Output:

```text
3
2
1
Done
```

## 3. What Is a Base Case?

A base case is the stopping condition.

Without a base case, a recursive function may continue calling itself until Python raises a `RecursionError`.

## 4. What Is a Recursive Case?

The recursive case is where the function calls itself with a smaller or simpler input.

Example:

```python
countdown(number - 1)
```

## 5. Factorial Using Recursion

Factorial of 5:

5 × 4 × 3 × 2 × 1 = 120

```python
def factorial(number):
    if number == 1:
        return 1

    return number * factorial(number - 1)

print(factorial(5))
```

Output:

```text
120
```

For this version, the input must be a positive integer. A production-quality implementation should also handle zero and negative inputs.

## 6. Factorial With Zero Handling

```python
def factorial(number):
    if number < 0:
        raise ValueError("Negative values are not supported")

    if number == 0 or number == 1:
        return 1

    return number * factorial(number - 1)

print(factorial(5))
```

Output:

```text
120
```

## 7. Fibonacci Sequence

The Fibonacci sequence starts with 0 and 1. Each next number is the sum of the previous two numbers.

```python
def fibonacci(number):
    if number <= 1:
        return number

    return fibonacci(number - 1) + fibonacci(number - 2)

print(fibonacci(6))
```

Output:

```text
8
```

This simple recursive implementation repeats calculations and becomes inefficient for larger inputs.

## 8. Sum of Numbers Using Recursion

```python
def calculate_sum(number):
    if number == 0:
        return 0

    return number + calculate_sum(number - 1)

print(calculate_sum(5))
```

Output:

```text
15
```

## 9. Recursive List Processing

```python
def sum_list(numbers):
    if not numbers:
        return 0

    return numbers[0] + sum_list(numbers[1:])

print(sum_list([10, 20, 30]))
```

Output:

```text
60
```

This slicing-based example creates smaller lists during recursion. For large lists, an iterative approach is generally more efficient.

## 10. Recursion vs Iteration

| Recursion | Iteration |
|---|---|
| Function calls itself | Uses loops |
| Needs a base case | Needs a loop condition |
| Uses call stack | Usually uses less call-stack memory |
| Can be elegant for nested structures | Often efficient for simple repeated work |
| May hit recursion limits | No Python recursion-depth limitation |

## 11. Recursion in Data Engineering

Recursion can help process hierarchical or nested data.

Example: traverse nested dictionaries.

```python
def display_nested(data):
    if isinstance(data, dict):
        for key, value in data.items():
            print(key)
            display_nested(value)

data = {
    "customer": {
        "address": {
            "city": "Chennai"
        }
    }
}

display_nested(data)
```

## 12. Important Points

- A recursive function calls itself.
- A base case stops recursion.
- A recursive case reduces the problem.
- Each call uses the function call stack.
- Deep recursion can cause `RecursionError`.
- Iteration is often preferable for straightforward loops.
- Recursion is useful for hierarchical structures and tree traversal.

## 13. Interview Questions

1. What is recursion?
2. What is a base case?
3. What is a recursive case?
4. What happens if there is no base case?
5. What is factorial?
6. What is the Fibonacci sequence?
7. What is the difference between recursion and iteration?
8. What is a recursion error?
9. Why can recursion consume more memory?
10. Where is recursion useful in Data Engineering?
