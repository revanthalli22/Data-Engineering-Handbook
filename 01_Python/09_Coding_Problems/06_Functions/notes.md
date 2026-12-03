# Function-Based Coding Problems

## 1. Why use functions?

Functions divide a program into reusable blocks.

```python
def add(a, b):
    return a + b

print(add(10, 20))
```

Output: `30`

## 2. Parameters and arguments

A parameter is a variable in the function definition. An argument is the actual value passed during a function call.

```python
def greet(name):
    print("Hello", name)

greet("Ravi")
```

## 3. Return values

`return` sends a result back to the caller.

```python
def calculate_total(values):
    return sum(values)
```

## 4. Common function interview patterns

- Factorial.
- Prime validation.
- Palindrome validation.
- Maximum and minimum.
- Duplicate detection.
- Frequency counting.
- Record validation.
- Reusable transformation functions.
- Functions with optional arguments.
- Functions returning multiple values.

## 5. `*args` and `**kwargs`

`*args` collects extra positional arguments into a tuple.

`**kwargs` collects extra keyword arguments into a dictionary.

## 6. Recursion

A recursive function calls itself. It needs a base case to stop recursion.

## 7. Interview questions

1. What is a function? A reusable block of code.
2. What is a parameter? A variable in a function definition.
3. What is an argument? A value passed to a function.
4. What does return do? Sends a result back to the caller.
5. Can a function return multiple values? Yes, commonly as a tuple.
6. What are default parameters? Parameters with predefined values.
7. What are `*args`? Variable positional arguments.
8. What are `**kwargs`? Variable keyword arguments.
9. What is recursion? A function calling itself.
10. What is a pure function? A function whose output depends only on its inputs and that has no side effects.
