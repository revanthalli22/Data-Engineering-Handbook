# Loops and Patterns – Practice Solutions

## Q1. Print numbers from 1 to 5.

```python
for i in range(1, 6):
    print(i)
```
Output:
```text
1
2
3
4
5
```

## Q2. Calculate the sum from 1 to 10.

```python
total = 0
for i in range(1, 11):
    total += i
print(total)
```
Output: `55`

## Q3. Print even numbers from 1 to 10.

```python
for i in range(1, 11):
    if i % 2 == 0:
        print(i)
```
Output:
```text
2
4
6
8
10
```

## Q4. Print a star triangle.

```python
for i in range(1, 4):
    print("*" * i)
```
Output:
```text
*
**
***
```

## Q5. Print an inverted triangle.

```python
for i in range(3, 0, -1):
    print("*" * i)
```
Output:
```text
***
**
*
```

## Q6. Print a number triangle.

```python
for i in range(1, 4):
    print(" ".join(str(j) for j in range(1, i + 1)))
```
Output:
```text
1
1 2
1 2 3
```

## Q7. Use enumerate to print index and value.

```python
for i, value in enumerate(["A", "B", "C"]):
    print(i, value)
```
Output:
```text
0 A
1 B
2 C
```

## Q8. Use zip to combine names and cities.

```python
names = ["Ravi", "Priya"]
cities = ["Chennai", "Mumbai"]

for name, city in zip(names, cities):
    print(name, city)
```
Output:
```text
Ravi Chennai
Priya Mumbai
```

## Q9. Print a multiplication table of 3.

```python
for i in range(1, 6):
    print(3 * i)
```
Output:
```text
3
6
9
12
15
```

## Q10. Explain break and continue.

**Answer:** `break` exits the loop. `continue` skips the current iteration and moves to the next one.

## Q11. Iterate through a nested list.

```python
data = [[1, 2], [3, 4]]

for row in data:
    for value in row:
        print(value)
```
Output:
```text
1
2
3
4
```

## Q12. Find the first number greater than 10.

```python
values = [2, 5, 12, 15]

for value in values:
    if value > 10:
        print(value)
        break
```
Output: `12`

## Q13. Count occurrences of 2.

```python
values = [2, 1, 2, 3, 2]
count = 0

for value in values:
    if value == 2:
        count += 1

print(count)
```
Output: `3`

## Q14. Print all pairs from two lists.

```python
for a in [1, 2]:
    for b in ["A", "B"]:
        print(a, b)
```
Output:
```text
1 A
1 B
2 A
2 B
```

## Q15. Reverse count from 5 to 1.

```python
for i in range(5, 0, -1):
    print(i)
```
Output:
```text
5
4
3
2
1
```
