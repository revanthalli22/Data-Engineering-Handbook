# Python Basics – Practice Solutions

## Q1. Check whether a number is even or odd.

```python
n = 14
print("Even" if n % 2 == 0 else "Odd")
```
Output: `Even`

## Q2. Find the largest of three numbers.

```python
a, b, c = 10, 30, 20
print(max(a, b, c))
```
Output: `30`

## Q3. Calculate the sum of numbers from 1 to 10.

```python
print(sum(range(1, 11)))
```
Output: `55`

## Q4. Calculate factorial of 5.

```python
n = 5
factorial = 1

for i in range(1, n + 1):
    factorial *= i

print(factorial)
```
Output: `120`

## Q5. Check whether 13 is prime.

```python
n = 13
is_prime = n >= 2

for i in range(2, int(n ** 0.5) + 1):
    if n % i == 0:
        is_prime = False
        break

print(is_prime)
```
Output: `True`

## Q6. Reverse an integer.

```python
n = 12345
print(int(str(n)[::-1]))
```
Output: `54321`

## Q7. Find the sum of digits.

```python
n = 1234
print(sum(int(digit) for digit in str(n)))
```
Output: `10`

## Q8. Generate the first six Fibonacci numbers.

```python
a, b = 0, 1
result = []

for _ in range(6):
    result.append(a)
    a, b = b, a + b

print(result)
```
Output: `[0, 1, 1, 2, 3, 5]`

## Q9. Count digits in a number.

```python
n = 98765
print(len(str(abs(n))))
```
Output: `5`

## Q10. Find the sum of even numbers from 1 to 10.

```python
print(sum(n for n in range(1, 11) if n % 2 == 0))
```
Output: `30`

## Q11. Print the multiplication table of 7.

```python
for i in range(1, 6):
    print(7 * i)
```
Output:
```text
7
14
21
28
35
```

## Q12. Check whether a number is divisible by both 3 and 5.

```python
n = 30
print(n % 3 == 0 and n % 5 == 0)
```
Output: `True`

## Q13. Calculate the average of a list.

```python
values = [10, 20, 30]
print(sum(values) / len(values))
```
Output: `20.0`

## Q14. Find numbers divisible by 5 between 1 and 30.

```python
print([n for n in range(1, 31) if n % 5 == 0])
```
Output: `[5, 10, 15, 20, 25, 30]`

## Q15. Explain factorial.

**Answer:** Factorial of a non-negative integer n is the product of all positive integers from 1 through n. By definition, 0! = 1.
