# Lists and Tuples – Practice Solutions

## Q1. Find the largest number without max().

```python
values = [10, 40, 20]
largest = values[0]

for value in values:
    if value > largest:
        largest = value

print(largest)
```
Output: `40`

## Q2. Find the second largest distinct number.

```python
values = [10, 40, 20, 40, 30]
print(sorted(set(values))[-2])
```
Output: `30`

## Q3. Remove duplicates preserving order.

```python
values = [1, 2, 1, 3, 2]
print(list(dict.fromkeys(values)))
```
Output: `[1, 2, 3]`

## Q4. Reverse a list.

```python
print([1, 2, 3][::-1])
```
Output: `[3, 2, 1]`

## Q5. Find common elements.

```python
a = [1, 2, 3]
b = [2, 3, 4]
print(sorted(set(a) & set(b)))
```
Output: `[2, 3]`

## Q6. Find missing number from 1 to 5.

```python
values = [1, 2, 4, 5]
print(5 * 6 // 2 - sum(values))
```
Output: `3`

## Q7. Flatten a nested list one level.

```python
nested = [[1, 2], [3, 4]]
print([x for group in nested for x in group])
```
Output: `[1, 2, 3, 4]`

## Q8. Rotate a list right by one.

```python
values = [1, 2, 3, 4]
print(values[-1:] + values[:-1])
```
Output: `[4, 1, 2, 3]`

## Q9. Find pairs with sum 10.

```python
values = [2, 8, 4, 6]

for i in range(len(values)):
    for j in range(i + 1, len(values)):
        if values[i] + values[j] == 10:
            print(values[i], values[j])
```
Output:
```text
2 8
4 6
```

## Q10. Check whether a list is a palindrome.

```python
values = [1, 2, 3, 2, 1]
print(values == values[::-1])
```
Output: `True`

## Q11. Separate even and odd numbers.

```python
values = [1, 2, 3, 4, 5]
even = [x for x in values if x % 2 == 0]
odd = [x for x in values if x % 2 != 0]

print(even)
print(odd)
```
Output:
```text
[2, 4]
[1, 3, 5]
```

## Q12. Merge two sorted lists.

```python
a = [1, 3, 5]
b = [2, 4, 6]
print(sorted(a + b))
```
Output: `[1, 2, 3, 4, 5, 6]`

## Q13. Find the unique elements.

```python
values = [1, 2, 2, 3, 4, 4]
print(sorted(set(values)))
```
Output: `[1, 2, 3, 4]`

## Q14. Unpack a tuple.

```python
customer = (101, "Ravi", "Chennai")
customer_id, name, city = customer

print(customer_id)
print(name)
print(city)
```
Output:
```text
101
Ravi
Chennai
```

## Q15. Explain list versus tuple.

**Answer:** Lists are mutable; tuples are immutable. Both are ordered sequences and support indexing and slicing.
