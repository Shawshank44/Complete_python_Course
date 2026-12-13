'''
A Regular Expression (Regex) in Python is a sequence of characters used to search, match, extract, split, or replace patterns in strings.
Python provides the built-in re module for working with regular expressions.

Common regex functions

| Function         | Purpose                                      |
| ---------------- | -------------------------------------------- |
| `re.match()`     | Matches pattern at the beginning of a string |
| `re.search()`    | Finds the first match anywhere               |
| `re.findall()`   | Returns all matches as a list                |
| `re.finditer()`  | Returns match objects for all matches        |
| `re.sub()`       | Replaces matched patterns                    |
| `re.split()`     | Splits a string using a pattern              |
| `re.fullmatch()` | Checks whether the entire string matches     |

Important regex special characters:

| Pattern | Meaning                      | Example     |
| ------- | ---------------------------- | ----------- |
| `.`     | Any character except newline | `a.c`       |
| `\d`    | Any digit (0–9)              | `\d+`       |
| `\D`    | Any non-digit                | `\D+`       |
| `\w`    | Letters, digits, underscore  | `\w+`       |
| `\W`    | Non-word character           | `\W`        |
| `\s`    | Whitespace                   | `\s+`       |
| `\S`    | Non-whitespace               | `\S+`       |
| `^`     | Beginning of string          | `^Hello`    |
| `$`     | End of string                | `world$`    |
| `*`     | Zero or more repetitions     | `a*`        |
| `+`     | One or more repetitions      | `a+`        |
| `?`     | Zero or one repetition       | `a?`        |
| `{n}`   | Exactly n repetitions        | `\d{4}`     |
| `{n,m}` | Between n and m repetitions  | `\d{2,5}`   |
| `[]`    | Character set                | `[abc]`     |
| `()`    | Capturing group              | `(abc)`     |
| `\\|`   | OR operator                  | `cat\\|dog` |

'''
# Import the regex module
import re

# Example 1: Find all numbers

text = """
The Andaman and Nicobar Islands is a union territory of India comprising 836 islands,
of which only 31 are inhabited.[5] The islands are grouped into two main clusters: the northern
Andaman Islands and the southern Nicobar Islands,
separated by the 150 km (93 mi)-wide Ten Degree Channel.
The capital and largest city of the territory, Port Blair
(officially Sri Vijaya Puram), is located approximately 1,190 km (740 mi) from Chennai and 1,255 km (780 mi) from Kolkata in mainland India.
The islands are situated between the Bay of Bengal to the west and the Andaman Sea to the east.
The northernmost point is 901 km (560 mi) from the mouth of the Hooghly River.
Indira Point, located at 6°45'10″N and 93°49'36″E on the southern tip of Great Nicobar, is the southernmost point of India.

"""
pattern = r"\d+"
result = re.findall(pattern,text)
print(result)


# Example 2: Extract email addresses
text = "Contact us at abc@gmail.com or xyz@yahoo.com"
pattern = r'[\w.-]+@[\w.-]+\.\w+'
result = re.findall(pattern, text)
print(result)


# Example 3: Replace text
text = "Python is easy. Python is powerful."
result = re.sub("Python", "Java", text)
print(result)

# Example 4: Validate a mobile number - Example for a 10-digit Indian mobile number starting with 6, 7, 8, or 9:
mobile = "9876543210"

pattern = r'^[6-9]\d{9}$'

if re.fullmatch(pattern, mobile):
    print("Valid mobile number")
else:
    print("Invalid mobile number")

# Example 5: Extract words
text = "Python programming is interesting!"
result = re.findall(r'\w+', text)
print(result)

# Difference between match(), search(), and findall()
text = "Python is easy. I love Python."
print(re.match("Python", text)) # First occurrence only if at the beginning
print(re.search("Python", text)) # First occurrence anywhere
print(re.findall("Python", text)) # All occurrences


'''
Practice problems
Try solving these using Python regex:
1. Extract all numbers from a string.
2. Extract all email addresses.
3. Validate an Indian mobile number.
4. Extract words starting with capital letters.
5. Find all words ending with ing.
6. Replace multiple spaces with a single space.
7. Extract dates in DD-MM-YYYY format.
8. Validate a password containing at least one uppercase letter, one lowercase letter, one digit, and one special character.

'''
