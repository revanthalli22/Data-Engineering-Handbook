# String Coding – Python Examples

# 01. Reverse a string
text = "python"
print("01.", text[::-1])

# 02. Palindrome
text = "madam"
print("\n02.", text == text[::-1])

# 03. Count characters
text = "data engineering"
print("\n03.", len(text))

# 04. Count vowels
text = "data engineering"
vowels = "aeiou"
count = sum(1 for ch in text.lower() if ch in vowels)
print("\n04.", count)

# 05. Count consonants
text = "python"
count = sum(
    1 for ch in text.lower()
    if ch.isalpha() and ch not in "aeiou"
)
print("\n05.", count)

# 06. Character frequency
text = "hello"
frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print("\n06.", frequency)

# 07. Duplicate characters
print("\n07.", [ch for ch in set(text) if text.count(ch) > 1])

# 08. Remove duplicate characters, preserving order
text = "programming"
result = ""

for char in text:
    if char not in result:
        result += char

print("\n08.", result)

# 09. Anagram check
a, b = "listen", "silent"
print("\n09.", sorted(a) == sorted(b))

# 10. First non-repeating character
text = "swiss"
result = next((ch for ch in text if text.count(ch) == 1), None)
print("\n10.", result)

# 11. First repeating character
text = "programming"
seen = set()
result = None

for ch in text:
    if ch in seen:
        result = ch
        break
    seen.add(ch)

print("\n11.", result)

# 12. Reverse words
sentence = "Python is useful"
print("\n12.", " ".join(sentence.split()[::-1]))

# 13. Count words
sentence = "Python is useful for data engineering"
print("\n13.", len(sentence.split()))

# 14. Longest word
sentence = "Python is useful for engineering"
print("\n14.", max(sentence.split(), key=len))

# 15. Replace spaces with underscores
text = "data engineering handbook"
print("\n15.", text.replace(" ", "_"))

# 16. Check whether a string contains only digits
print("\n16.", "12345".isdigit())

# 17. Count uppercase letters
text = "PyTHon"
print("\n17.", sum(ch.isupper() for ch in text))

# 18. Convert to title case
print("\n18.", "data engineering".title())

# 19. Check substring
print("\n19.", "data" in "data engineering")

# 20. Remove whitespace
print("\n20.", "  Python  ".strip())

# 21. Count a specific character
print("\n21.", "banana".count("a"))

# 22. Find character position
print("\n22.", "python".find("t"))

# 23. Check prefix
print("\n23.", "python".startswith("py"))

# 24. Check suffix
print("\n24.", "file.csv".endswith(".csv"))

# 25. Most frequent character
text = "banana"
frequency = {}

for ch in text:
    frequency[ch] = frequency.get(ch, 0) + 1

print("\n25.", max(frequency, key=frequency.get))
