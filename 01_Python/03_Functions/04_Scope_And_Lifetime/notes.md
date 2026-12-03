# Python Variable Scope and Lifetime

## 1. What Is Scope?

Scope determines where a variable can be accessed in a Python program.

A variable may be available inside a function, outside a function, or within a nested function.

## 2. Types of Scope – LEGB Rule

Python follows the LEGB rule when looking up variable names.

1. Local.
2. Enclosing.
3. Global.
4. Built-in.

## 3. Local Scope

A variable created inside a function is normally local to that function.

```python
def display():
    message = "Hello Python"
    print(message)

display()
```

Output:

```text
Hello Python
```

The variable `message` cannot normally be accessed outside the function.

## 4. Global Scope

A variable created outside functions is global to the module.

```python
company = "GainInsights"

def display():
    print(company)

display()
print(company)
```

Output:

```text
GainInsights
GainInsights
```

## 5. Local Variable With the Same Name

A local variable can have the same name as a global variable.

```python
value = 100

def display():
    value = 200
    print(value)

display()
print(value)
```

Output:

```text
200
100
```

The local variable does not replace the global variable.

## 6. The global Keyword

Use `global` when a function needs to reassign a module-level global variable.

```python
count = 0

def update_count():
    global count
    count = count + 1

update_count()

print(count)
```

Output:

```text
1
```

Avoid unnecessary global variables in large applications.

## 7. Enclosing Scope

An enclosing variable belongs to an outer function containing an inner function.

```python
def outer():
    message = "Data Engineering"

    def inner():
        print(message)

    inner()

outer()
```

Output:

```text
Data Engineering
```

## 8. The nonlocal Keyword

`nonlocal` allows an inner function to reassign a variable in its nearest enclosing function scope.

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1

    inner()
    print(count)

outer()
```

Output:

```text
1
```

`nonlocal` does not refer to a global variable.

## 9. Built-in Scope

Python provides built-in names such as:

- `print()`
- `len()`
- `sum()`
- `max()`
- `min()`
- `range()`

These names are available without defining them yourself.

## 10. Variable Lifetime

Lifetime describes how long a variable exists.

A local variable is generally available during the execution of its function call.

A global variable generally remains available while its module is loaded.

A returned object can continue to exist after the function finishes if another reference holds it.

## 11. Scope in Nested Functions

```python
def outer():
    department = "Data Engineering"

    def inner():
        role = "Developer"
        print(department)
        print(role)

    inner()

outer()
```

Output:

```text
Data Engineering
Developer
```

## 12. Data Engineering Example

Avoid using global variables to share pipeline state when a function can receive the required values explicitly.

Preferred approach:

```python
def process_data(records, source_name):
    print("Source:", source_name)
    print("Records:", len(records))

data = [1, 2, 3]

process_data(data, "PostgreSQL")
```

## 13. Interview Questions

1. What is variable scope?
2. Explain the LEGB rule.
3. What is a local variable?
4. What is a global variable?
5. What is the global keyword?
6. What is an enclosing scope?
7. What is the nonlocal keyword?
8. What is built-in scope?
9. What is variable lifetime?
10. What happens when a local and global variable have the same name?
11. Why should global variables be used carefully?
12. What is the difference between global and nonlocal?
