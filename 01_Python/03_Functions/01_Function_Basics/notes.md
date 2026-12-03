# Python Functions – Basics

## 1. What is a Function?

A function is a reusable block of code designed to perform a particular task.

Instead of writing the same code repeatedly, we can write it once inside a function and call it whenever required.

### Real-world example

Imagine a data pipeline that needs to calculate the total sales amount.

Without a function, we may repeat the calculation in multiple places.

With a function, we write the calculation once and reuse it.

## 2. Why Do We Need Functions?

1. Code reusability.
2. Reduced code duplication.
3. Better readability.
4. Easier debugging.
5. Easier maintenance.
6. Modular programming.

## 3. Function Syntax

```python
def function_name():
    # Function body
    statement
```

Explanation:

- `def`: Python keyword used to define a function.
- `function_name`: Name of the function.
- `()`: Parentheses used for parameters.
- `:`: Marks the beginning of the function body.
- Indentation: Defines the statements belonging to the function.

## 4. Creating and Calling a Function

```python
def greet():
    print("Hello, welcome to Python!")

greet()
```

Output:

```text
Hello, welcome to Python!
```

Defining a function does not automatically execute it. We must call it.

## 5. Function Without Parameters

```python
def display_message():
    print("Learning Python Functions")

display_message()
```

Output:

```text
Learning Python Functions
```

## 6. Function With Parameters

Parameters are variables specified in the function definition.

```python
def greet(name):
    print("Hello", name)

greet("Revanth")
```

Output:

```text
Hello Revanth
```

Here:
- `name` is a parameter.
- `"Revanth"` is an argument.

## 7. Multiple Parameters

```python
def add_numbers(a, b):
    print(a + b)

add_numbers(10, 20)
```

Output:

```text
30
```

## 8. Function With Return Value

```python
def add_numbers(a, b):
    return a + b

result = add_numbers(10, 20)

print(result)
```

Output:

```text
30
```

`return` sends a value back to the caller. We will study it in detail in Topic 03.

## 9. Function Calling Another Function

```python
def get_sales():
    return 5000

def display_sales():
    amount = get_sales()
    print("Total Sales:", amount)

display_sales()
```

Output:

```text
Total Sales: 5000
```

## 10. Function With Conditional Logic

```python
def check_amount(amount):
    if amount > 1000:
        print("High Value")
    else:
        print("Normal Value")

check_amount(1500)
```

Output:

```text
High Value
```

## 11. Function With a Loop

```python
def display_numbers():
    for number in range(1, 6):
        print(number)

display_numbers()
```

Output:

```text
1
2
3
4
5
```

## 12. Real-World Data Engineering Example

Suppose we receive a list of sales records and need to calculate the total.

```python
def calculate_total_sales(sales):
    total = 0

    for amount in sales:
        total = total + amount

    return total

sales_data = [1000, 2000, 3000]

result = calculate_total_sales(sales_data)

print("Total Sales:", result)
```

Output:

```text
Total Sales: 6000
```

## 13. Important Rules

- Function names should be meaningful.
- Function definitions use `def`.
- Indentation is mandatory.
- A function runs only when called.
- Functions can accept zero or more parameters.
- Functions can return values.
- A function can call another function.

## 14. Common Mistakes

### Forgetting parentheses while calling

Incorrect:

```python
greet
```

Correct:

```python
greet()
```

### Incorrect indentation

Incorrect:

```python
def greet():
print("Hello")
```

Correct:

```python
def greet():
    print("Hello")
```

### Calling before defining

Define the function before calling it during normal top-to-bottom execution.

## 15. Interview Questions

1. What is a function in Python?
2. Why do we use functions?
3. What is the difference between defining and calling a function?
4. What is a parameter?
5. What is an argument?
6. Can a function have no parameters?
7. Can a function call another function?
8. Can a function contain loops?
9. What is the purpose of indentation?
10. What is the difference between `print()` and `return`?
11. Can a function return a list?
12. Can we define multiple functions in one Python file?
13. What happens if a function is defined but never called?
14. What is code reusability?
15. Give a Data Engineering use case for a function.

## Quick Revision

| Concept | Meaning |
|---|---|
| `def` | Defines a function |
| Function name | Identifies the function |
| Parameter | Variable in function definition |
| Argument | Actual value passed to a function |
| Function call | Executes the function |
| `return` | Sends a value back |
| Indentation | Defines the function body |
