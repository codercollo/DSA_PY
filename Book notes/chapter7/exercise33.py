import itertools
import string

"""
Generates and prints every possible lowercase string of length n.

Big O Analysis:
 - Time Complexity: O(26^N) where N is the length of the password string.
 - For length 1, there are 26^1 = 26 combinations.
 - For length 2, there are 26 * 26 = 26^2 = 676 combinations
 - Each time N increases by just 1 character, the total  number of steps
   multiples by 26 (exponential growth) this this is O(2^N) exponential time complexity
"""


def every_password(n):

    # Generate every combination of length n from 'a' to 'z' (26^N steps)
    for combo in itertools.product(string.ascii_lowercase, repeat=n):
        print("".join(combo))


every_password(2)
