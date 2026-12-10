"""
Use Big O Notation to describe the time complexity of the following
function. The function returns true if the array is a "100 Sum Array"
and false if it is not.

A "100 Sum Array" meets the following criteria

- Its first and last numbers add up to 100
- Its second and second last numbers add up to 100
- Its third and third last numbers add up to 100 and so on


"""

# Big O Analysis:
"""
- Time Complexity: O(N) where N is the number of elements in the array:
- The 'while' loop moves two pointers inward until they meet at the midpoint
  running N /2 time in the worst case (when it is a valid 100-Sum Array).
- Thus O(N)
- Best case: O(1) if the very first and last elements dont add up to 100  
"""


def one_hundred_sum(array):
    left_index = 0
    right_index = len(array) - 1

    while left_index < len(array) / 2:
        if array[left_index] + array[right_index] != 100:
            return False

        left_index += 1
        right_index -= 1

    return True


print(one_hundred_sum([20, 40, 60, 80]))
print(one_hundred_sum([10, 20, 30, 40]))
