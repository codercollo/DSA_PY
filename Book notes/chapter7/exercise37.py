"""
Use Big O Notation to describe the time complexity of the following func-
tion. This function finds the greatest product of three numbers from a
given array:
"""

"""
Finds the greatest product of any three numbers from a given list.

 Big O Analysis:
 - Time Complexity: O(N3) Cubic Time where N is the number of elements
   in the array.
 - The outer loop i, middle loop j and innermost loop k are nested
   inside one another and all scale relative to N.
 - Even though j starts at i + j and k starts at j + i which trims the exact
   step count down to roughly N3 / 6 thus O(N3)    
"""


def largest_product(array):
    largest_product_so_far = array[0] * array[1] * array[2]
    i = 0

    while i < len(array):
        j = i + 1
        while j < len(array):
            k = j + 1
            while k < len(array):
                if array[i] * array[j] * array[k] > largest_product_so_far:
                    laraget_product_so_far = array[i] * array[j] * array[k]

                k += 1
            j += 1
        i += 1

    return largest_product_so_far


print(largest_product([1, 2, 3, 4, 5]))
