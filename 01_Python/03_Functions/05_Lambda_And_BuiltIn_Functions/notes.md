# Python Lambda and Built-in Functions

## 1. What Is a Lambda Function?

A lambda function is a small anonymous function created using the `lambda` keyword.

Anonymous means it does not need a normal function name.

Syntax:

```python
lambda arguments: expression
```

Example:

```python
square = lambda number: number * number

print(square(5))
```

Output:

```text
25
```

## 2. Normal Function vs Lambda

Normal function:

```python
def square(number):
    return number * number
```

Lambda:

```python
square = lambda number: number * number
```

Both calculate the square.

Use normal functions when logic is complex or requires multiple statements.

## 3. Lambda With Multiple Arguments

```python
add = lambda a, b: a + b

print(add(10, 20))
```

Output:

```text
30
```

## 4. Lambda With Conditional Expression

```python
check = lambda number: "Even" if number % 2 == 0 else "Odd"

print(check(8))
```

Output:

```text
Even
```

## 5. Built-in Functions

Python provides ready-made functions.

Common examples:

| Function | Purpose |
|---|---|
| `print()` | Display output |
| `len()` | Get length |
| `type()` | Get data type |
| `sum()` | Calculate sum |
| `min()` | Find minimum |
| `max()` | Find maximum |
| `sorted()` | Return sorted list |
| `range()` | Generate number sequence |
| `enumerate()` | Get index and value |
| `zip()` | Combine iterables |
| `any()` | Check whether any item is true |
| `all()` | Check whether all items are true |

## 6. map()

`map()` applies a function to every item in an iterable.

Syntax:

```python
map(function, iterable)
```

Example:

```python
numbers = [1, 2, 3]

result = map(lambda x: x * 2, numbers)

print(list(result))
```

Output:

```text
[2, 4, 6]
```

In Python 3, `map()` returns an iterator, so we often convert it to a list to display its values.

## 7. filter()

`filter()` keeps items for which a function returns True.

Example:

```python
numbers = [1, 2, 3, 4, 5, 6]

result = filter(lambda x: x % 2 == 0, numbers)

print(list(result))
```

Output:

```text
[2, 4, 6]
```

## 8. sorted() With Lambda

We can sort complex data using a key function.

```python
employees = [
    {"name": "A", "salary": 30000},
    {"name": "B", "salary": 50000}
]

result = sorted(employees, key=lambda x: x["salary"])

print(result)
```

## 9. enumerate()

`enumerate()` provides both index and value.

```python
names = ["A", "B", "C"]

for index, name in enumerate(names):
    print(index, name)
```

## 10. zip()

`zip()` combines corresponding items from multiple iterables.

```python
names = ["A", "B"]
scores = [90, 80]

print(list(zip(names, scores)))
```

Output:

```text
[('A', 90), ('B', 80)]
```

## 11. any() and all()

`any()` returns True if at least one item is truthy.

`all()` returns True if every item is truthy.

```python
values = [True, False, True]

print(any(values))
print(all(values))
```

Output:

```text
True
False
```

## 12. Data Engineering Example

Convert source records into uppercase names:

```python
names = ["rahul", "revanth", "kiran"]

result = list(map(lambda name: name.upper(), names))

print(result)
```

Output:

```text
['RAHUL', 'REVANTH', 'KIRAN']
```

Filter successful transactions:

```python
transactions = [
    {"id": 1, "status": "SUCCESS"},
    {"id": 2, "status": "FAILED"}
]

result = list(
    filter(lambda x: x["status"] == "SUCCESS", transactions)
)

print(result)
```

## 13. Important Points

- Lambda functions contain a single expression.
- Lambda expressions return their expression's result.
- `map()` transforms items.
- `filter()` selects items.
- `sorted()` sorts an iterable.
- `enumerate()` provides indexes and values.
- `zip()` combines iterables.
- `map()` and `filter()` return iterators in Python 3.

## 14. Interview Questions

1. What is a lambda function?
2. What is the syntax of lambda?
3. How is lambda different from def?
4. Can lambda contain multiple statements?
5. What is map()?
6. What is filter()?
7. What is the difference between map and filter?
8. What does sorted() do?
9. What is the purpose of key in sorted()?
10. What does enumerate() do?
11. What does zip() do?
12. Explain any() and all().
13. Why do we convert map output to list?
14. Give a Data Engineering use case for map and filter.
