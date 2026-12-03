# String Coding – Practice Solutions

## Q1. Reverse a string.

```python
print("Python"[::-1])
```
Output: `nohtyP`

## Q2. Check whether a string is a palindrome.

```python
text = "level"
print(text == text[::-1])
```
Output: `True`

## Q3. Count vowels.

```python
text = "education"
print(sum(1 for ch in text if ch in "aeiou"))
```
Output: `5`

## Q4. Count each character.

```python
text = "hello"
result = {}

for ch in text:
    result[ch] = result.get(ch, 0) + 1

print(result)
```
Output:
```text
{'h': 1, 'e': 1, 'l': 2, 'o': 1}
```

## Q5. Remove duplicate characters.

```python
text = "banana"
result = ""

for ch in text:
    if ch not in result:
        result += ch

print(result)
```
Output: `ban`

## Q6. Check whether two strings are anagrams.

```python
a, b = "listen", "silent"
print(sorted(a) == sorted(b))
```
Output: `True`

## Q7. Find the first non-repeating character.

```python
text = "swiss"

for ch in text:
    if text.count(ch) == 1:
        print(ch)
        break
```
Output: `w`

## Q8. Reverse the words in a sentence.

```python
text = "Python is powerful"
print(" ".join(text.split()[::-1]))
```
Output: `powerful is Python`

## Q9. Find the longest word.

```python
text = "Python is useful for engineering"
print(max(text.split(), key=len))
```
Output: `engineering`

## Q10. Count words in a sentence.

```python
text = "Python helps data engineers"
print(len(text.split()))
```
Output: `4`

## Q11. Find the most frequent character.

```python
text = "banana"
counts = {}

for ch in text:
    counts[ch] = counts.get(ch, 0) + 1

print(max(counts, key=counts.get))
```
Output: `a`

## Q12. Check whether a string contains only digits.

```python
print("12345".isdigit())
```
Output: `True`

## Q13. Count uppercase letters.

```python
text = "PyTHon"
print(sum(ch.isupper() for ch in text))
```
Output: `3`

## Q14. Find duplicate characters.

```python
text = "programming"
duplicates = sorted({ch for ch in text if text.count(ch) > 1})
print(duplicates)
```
Output: `['g', 'm', 'r']`

## Q15. Explain `split()` and `join()`.

**Answer:** `split()` breaks a string into a list. `join()` combines strings from an iterable using a separator.
