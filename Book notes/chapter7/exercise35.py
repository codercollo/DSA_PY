"""
Merge two sorted lists together into a single new sorted list

Use Big O Notation to describe the time complexity of the following
function. It merges two sorted arrays together to create a new sorted array
containing all the values from both arrays


Big O Analysis:
  - Time Complexity: O(N + M), where N is the length of array_1 and M  is
    the length of array_2.
  - Each iteration of the while loop appends exactly  one item to new_array
    and advances one of the two pointers by 1.
  - Because the loop  finishes onces every item from both lists has been
    added, it runs N +M times total.
  - NB If we  define N as the combined total of elements across both lists
    it can also be described as O(N), since it process each item once.
"""

"""
mR
"""


def merge(array_1, array_2):
    new_array = []
    array_1_pointer = 0
    array_2_pointer = 0

    while array_1_pointer < len(array_1) or array_2_pointer < len(array_2):
        if array_1_pointer >= len(array_1):
            new_array.append(array_2[array_2_pointer])
            array_2_pointer += 1

        elif array_2_pointer >= len(array_2):
            new_array.append(array_1[array_1_pointer])
            array_1_pointer += 1

        elif array_1[array_1_pointer] < array_2[array_2_pointer]:
            new_array.append(array_1[array_1_pointer])
            array_1_pointer += 1

        else:
            new_array.append(array_2[array_2_pointer])
            array_2_pointer += 1
    return new_array


list_a = [1, 4, 7]
list_b = [2, 3, 6, 8]
print(merge(list_a, list_b))
