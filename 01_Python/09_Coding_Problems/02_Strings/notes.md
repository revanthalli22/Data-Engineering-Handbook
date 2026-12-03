# String Coding Problems

## 1. What is a string?

A string is an immutable sequence of characters.

```python
name = "Python"
```

Strings support indexing, slicing, iteration, and many built-in methods.

## 2. Important string methods

| Method | Purpose |
|---|---|
| `lower()` | Lowercase |
| `upper()` | Uppercase |
| `strip()` | Remove surrounding whitespace |
| `replace()` | Replace text |
| `split()` | Split into a list |
| `join()` | Join strings |
| `find()` | Find a substring position |
| `count()` | Count occurrences |
| `startswith()` | Check prefix |
| `endswith()` | Check suffix |
| `isalnum()` | Check letters and digits |
| `isalpha()` | Check letters |
| `isdigit()` | Check digits |

## 3. String indexing and slicing

```python
text = "PYTHON"

print(text[0])
print(text[-1])
print(text[1:4])
```

Output:
```text
P
N
YTH
```

## 4. Reverse a string

```python
text = "python"
print(text[::-1])
```

Output: `nohtyp`

## 5. Palindrome

A palindrome reads the same forward and backward.

Examples: `madam`, `level`.

```python
text = "madam"
print(text == text[::-1])
```

Output: `True`

For case-insensitive checking, normalize the input first.

## 6. Character frequency

A dictionary can count each character.

```python
text = "hello"
counts = {}

for char in text:
    counts[char] = counts.get(char, 0) + 1

print(counts)
```

Output:
```text
{'h': 1, 'e': 1, 'l': 2, 'o': 1}
```

## 7. Anagrams

Two strings are anagrams when they contain the same characters with the same frequencies, ignoring order.

```python
a = "listen"
b = "silent"

print(sorted(a) == sorted(b))
```

Output: `True`

## 8. Common interview patterns

- Reverse a string.
- Palindrome check.
- Count vowels and consonants.
- Character frequency.
- First non-repeating character.
- Remove duplicate characters.
- Find duplicate characters.
- Check anagrams.
- Reverse words in a sentence.
- Find the longest word.
- Count words.
- Find the most frequent character.

## 9. Time complexity

- String traversal: O(n).
- Slicing a string of length n: O(n).
- Sorting characters: O(n log n).
- Dictionary frequency counting: O(n) average time.

## 10. Interview questions

1. Are strings mutable? No.
2. What does `[::-1]` do? Reverses a sequence.
3. What does `split()` return? A list.
4. What does `join()` do? Combines iterable strings.
5. What is an anagram? Two strings with the same character frequencies.
6. What is a palindrome? A sequence equal to its reverse.
7. Why use a dictionary for frequency counting? Average O(1) key lookup and update.
8. Difference between `find()` and `index()`? `find()` returns -1 if not found; `index()` raises ValueError.
