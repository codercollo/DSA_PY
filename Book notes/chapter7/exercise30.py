# Determines whether a given string reads the same forward
# and backward ()Palindrome.

"""
Big O Analysis
- Time Complexity: O(N) where N is the length of the string
- The while loop stops once "left_index" reaches the midpoint of the string
- running N / 2 times in the worst case (when the string is a palindrome)
- Best case: O(1) if the verry first and last characters dont match
"""


def is_Palindrome(string):
    # Start left_index at index 0
    left_index = 0

    # Start right_index at last index of string
    right_index = len(string) - 1

    # Iterate until left_index reaches the middle of the string
    while left_index < len(string) / 2:
        # If the character on the left doesn't equal the character
        # on the right, the string is  not a palindrome
        if string[left_index] != string[right_index]:
            return False

        # Move left_index one to the right
        left_index += 1

        # Move right_index one to the right
        right_index -= 1

        # If we got through the entire loop without
        # finding any mismatches, the string must be a palidrome
        return True


print(is_Palindrome("racecar"))
