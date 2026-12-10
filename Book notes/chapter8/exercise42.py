"""
Write a function that returns the first non-duplicated character in a string.
For example, the string, "minimum" has two characters that only exist
once—the "n" and the "u", so your function should return the "n", since it
occurs first. The function should have an efficiency of O(N).
"""


def non_duplicate_char(word):
    counts = {}

    for char in word:
        if char in counts:
            counts[char] += 1
        else:
            counts[char] = 1

    for char in word:
        if counts[char] == 1:
            return char

    return None


print(non_duplicate_char("minimum"))
