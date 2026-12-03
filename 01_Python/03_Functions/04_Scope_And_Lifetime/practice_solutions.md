# Scope and Lifetime – Practice Solutions

## Beginner Questions

### 1. Create a local variable inside a function.

```python
def greet():
    message = "Hello"
    print(message)

greet()
```

Output:

```text
Hello
```

### 2. Create a global variable and access it inside a function.

```python
company = "GainInsights"

def display():
    print(company)

display()
```

Output:

```text
GainInsights
```

### 3. Demonstrate local and global variables with the same name.

```python
value = 10

def show():
    value = 20
    print(value)

show()
print(value)
```

Output:

```text
20
10
```

### 4. Use the global keyword to update a variable.

```python
count = 0

def update():
    global count
    count += 1

update()
print(count)
```

Output:

```text
1
```

### 5. Demonstrate enclosing scope.

```python
def outer():
    message = "Python"

    def inner():
        print(message)

    inner()

outer()
```

Output:

```text
Python
```

### 6. Use nonlocal to update an enclosing variable.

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

## Intermediate Questions

### 7. Demonstrate built-in scope.

```python
numbers = [10, 20, 30]

print(len(numbers))
print(sum(numbers))
```

Output:

```text
3
60
```

### 8. Demonstrate independent local variables.

```python
def counter():
    value = 0
    value += 1
    print(value)

counter()
counter()
```

Output:

```text
1
1
```

### 9. Demonstrate the LEGB rule.

```python
name = "Global"

def outer():
    name = "Enclosing"

    def inner():
        name = "Local"
        print(name)

    inner()

outer()
```

Output:

```text
Local
```

### 10. Pass data instead of using global state.

```python
def calculate_total(numbers):
    return sum(numbers)

print(calculate_total([10, 20, 30]))
```

Output:

```text
60
```

## Data Engineering Questions

### 11. Pass a source name into a processing function.

```python
def process(records, source):
    print("Source:", source)
    print("Count:", len(records))

process([1, 2, 3], "PostgreSQL")
```

Output:

```text
Source: PostgreSQL
Count: 3
```

### 12. Return a locally created summary.

```python
def create_summary(records):
    summary = {
        "count": len(records),
        "total": sum(records)
    }

    return summary

print(create_summary([100, 200, 300]))
```

Output:

```text
{'count': 3, 'total': 600}
```

### 13. Use nonlocal to maintain an enclosing counter.

```python
def create_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment

counter = create_counter()

print(counter())
print(counter())
```

Output:

```text
1
2
```

## Interview Questions

1. Explain LEGB.
2. What is the difference between local and global scope?
3. What does `global` do?
4. What does `nonlocal` do?
5. Can an inner function access an outer function variable?
6. What is built-in scope?
7. Explain variable lifetime.
8. Why should global state be avoided in ETL applications?
9. What happens when a local variable has the same name as a global variable?
10. How can data be passed safely between functions?

## Revision Challenge

Create a function that returns another function. The inner function should maintain a counter using `nonlocal`.

Expected output:

```text
1
2
3
```

Solution:

```python
def create_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment

counter = create_counter()

print(counter())
print(counter())
print(counter())
```
