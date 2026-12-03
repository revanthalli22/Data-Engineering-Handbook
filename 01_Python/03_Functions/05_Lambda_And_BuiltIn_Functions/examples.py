# ============================================================
# LAMBDA AND BUILT-IN FUNCTIONS
# ============================================================

# Example 01: Normal function

def square(number):
    return number * number

print(square(5))


# Example 02: Lambda function

square_lambda = lambda number: number * number

print(square_lambda(5))


# Example 03: Lambda with two arguments

add = lambda a, b: a + b

print(add(10, 20))


# Example 04: Lambda with condition

check = lambda number: "Even" if number % 2 == 0 else "Odd"

print(check(8))


# Example 05: len()

names = ["A", "B", "C"]

print(len(names))


# Example 06: sum()

numbers = [10, 20, 30]

print(sum(numbers))


# Example 07: min() and max()

numbers = [10, 50, 30]

print(min(numbers))
print(max(numbers))


# Example 08: sorted()

numbers = [5, 2, 8, 1]

print(sorted(numbers))


# Example 09: sorted in descending order

print(sorted(numbers, reverse=True))


# Example 10: map() with lambda

numbers = [1, 2, 3, 4]

result = map(lambda x: x * 2, numbers)

print(list(result))


# Example 11: map() to uppercase

names = ["rahul", "revanth"]

result = map(lambda name: name.upper(), names)

print(list(result))


# Example 12: filter() even numbers

numbers = [1, 2, 3, 4, 5, 6]

result = filter(lambda x: x % 2 == 0, numbers)

print(list(result))


# Example 13: filter() positive numbers

numbers = [-5, 10, -2, 20]

result = filter(lambda x: x > 0, numbers)

print(list(result))


# Example 14: sorted() with dictionary key

employees = [
    {"name": "A", "salary": 30000},
    {"name": "B", "salary": 50000},
    {"name": "C", "salary": 40000}
]

result = sorted(employees, key=lambda x: x["salary"])

print(result)


# Example 15: enumerate()

names = ["Rahul", "Revanth", "Kiran"]

for index, name in enumerate(names):
    print(index, name)


# Example 16: enumerate() with custom start

for index, name in enumerate(names, start=1):
    print(index, name)


# Example 17: zip()

names = ["A", "B"]
scores = [90, 80]

print(list(zip(names, scores)))


# Example 18: any()

values = [False, False, True]

print(any(values))


# Example 19: all()

values = [True, True, True]

print(all(values))


# Example 20: type()

value = 100

print(type(value))


# Example 21: range()

for number in range(1, 6):
    print(number)


# Example 22: Data Engineering - transform records

names = ["rahul", "revanth", "kiran"]

result = list(map(lambda x: x.upper(), names))

print(result)


# Example 23: Data Engineering - filter transactions

transactions = [
    {"id": 1, "status": "SUCCESS", "amount": 1000},
    {"id": 2, "status": "FAILED", "amount": 2000},
    {"id": 3, "status": "SUCCESS", "amount": 3000}
]

successful = list(
    filter(lambda x: x["status"] == "SUCCESS", transactions)
)

print(successful)


# Example 24: Sort transactions by amount

sorted_transactions = sorted(
    transactions,
    key=lambda x: x["amount"],
    reverse=True
)

print(sorted_transactions)
