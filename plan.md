# Count number of characters in a string
- function signature
- edge cases
- examples of behaviour

### function/method signature
```python
"""
Parameters:
  - text, string, eg. "Life is amazing"
  - char, string, eg. "a"
Returns:
  - int, eg. 8 // or a str if the text was empty
Side effects:
  - n/a
Notes/Edge cases
  - should return a string saying "Empty string, nothing to count" when empty string passed in
"""
def count_characters(text, char):
    pass

```

### examples
```python
from lib.count_characters import count_characters

"""
Returns 2 when 2x 'a' characters are found in the string
"""
actual = count_characters("Life is amazing", "a")
expected = 2

assert actual == expected


"""
Returns 3 when 3x 'l' characters are found in the string
"""
actual = count_characters("Hello world", "l")
expected = 3

assert actual == expected


"""
Returns "Empty string, nothing to count" when the text parameter is just an empty string
"""
actual = count_characters("", "l")
expected = "Empty string, nothing to count"

assert actual == expected

```
