# Python Basics – Coding Examples

# 01. Add two numbers
a, b = 10, 20
print("01.", a + b)

# 02. Even or odd
number = 7
print("\n02.", "Even" if number % 2 == 0 else "Odd")

# 03. Positive, negative, or zero
number = -5

if number > 0:
    result = "Positive"
elif number < 0:
    result = "Negative"
else:
    result = "Zero"

print("\n03.", result)

# 04. Largest of two numbers
a, b = 15, 25
print("\n04.", max(a, b))

# 05. Largest of three numbers
a, b, c = 10, 40, 25
print("\n05.", max(a, b, c))

# 06. Sum of first N natural numbers
n = 5
total = 0

for number in range(1, n + 1):
    total += number

print("\n06.", total)

# 07. Multiplication table
number = 5

print("\n07.")
for i in range(1, 6):
    print(number, "x", i, "=", number * i)

# 08. Factorial
n = 5
factorial = 1

for i in range(1, n + 1):
    factorial *= i

print("\n08.", factorial)

# 09. Count digits
number = 12345
count = len(str(abs(number)))
print("\n09.", count)

# 10. Sum of digits
number = 1234
total = 0

for digit in str(abs(number)):
    total += int(digit)

print("\n10.", total)

# 11. Reverse a number
number = 1234
reversed_number = int(str(abs(number))[::-1])
print("\n11.", reversed_number)

# 12. Prime number
number = 17
is_prime = number >= 2

for i in range(2, int(number ** 0.5) + 1):
    if number % i == 0:
        is_prime = False
        break

print("\n12.", is_prime)

# 13. Fibonacci sequence
a, b = 0, 1
sequence = []

for _ in range(7):
    sequence.append(a)
    a, b = b, a + b

print("\n13.", sequence)

# 14. Sum of even numbers
numbers = [1, 2, 3, 4, 5, 6]
total = sum(n for n in numbers if n % 2 == 0)
print("\n14.", total)

# 15. Calculate average
numbers = [10, 20, 30, 40]
print("\n15.", sum(numbers) / len(numbers))

# 16. Swap two variables
a, b = 10, 20
a, b = b, a
print("\n16.", a, b)

# 17. Check divisibility by 5
number = 25
print("\n17.", number % 5 == 0)

# 18. Calculate power
print("\n18.", 2 ** 5)

# 19. Find numbers divisible by 3
result = [n for n in range(1, 16) if n % 3 == 0]
print("\n19.", result)

# 20. Sum numbers until zero
numbers = [10, 20, 30, 0, 50]
total = 0

for number in numbers:
    if number == 0:
        break
    total += number

print("\n20.", total)
