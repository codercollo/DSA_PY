"""
Use Big O Notation to describe the time complexity of the following func-
tion. This function solves a famous problem known as “finding a needle
in the haystack.”
Both the needle and haystack are strings. For example, if the needle is
"def" and the haystack is "abcdefghi", the needle is contained somewhere in
the haystack, as "def" is a substring of "abcdefghi". However, if the needle
is "dd", it cannot be found in the haystack of "abcdefghi".
This function returns true or false, depending on whether the needle can
be found in the haystack:
"""

"""

Returns True if needle is found as a substring inside haystack and false otherwise


Big O Analysis:
- Time Complexity: O(N*M) where N is the length of haystack and M is the length of needle
- Why not O(N2) - because needle and hasystack are two separate inputs with 
  independent lengths, we write O(N * M) instead of O(N2)

"""


def find_needle(needle, haystack):
    needle_index = 0
    haystack_index = 0

    while haystack_index < len(haystack):
        if needle[needle_index] == haystack[haystack_index]:
            found_needle = True

            while needle_index < len(needle):
                if (
                    haystack_index + needle_index >= len(haystack)
                    or needle[needle_index] != haystack[haystack_index + needle_index]
                ):
                    found_needle = False
                    break

                needle_index += 1

                if found_needle:
                    return True

                needle_index = 0

                haystack_index += 1

    return False


print(find_needle("def", "abcdefghi"))
print(find_needle("dd", "abcdefghi"))
