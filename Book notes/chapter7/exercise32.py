# Returns the product of every number from array1 multplied
# by every number from array2

"""
Big O Analysis:
- Time Complexity: O(N * M) where N is the length of array1 and
  M is the length of array2
- Because the two arrays can grow independently of each other, we cannot
  combine them into a single N.
- Range of performance: If N and M are equal, it behaves like O(N2).
  If M is very small e.g: 1,  it behaves closer to O(N)
- Since we need every pairing between two completely seperate lists,
  both loops must start from index 0 (for i in array) rather than
  skipping indexes like in the single-array version.
"""


def two_number_products(array1, array2):
    products = []

    for i in array1:
        for j in array2:
            products.append(i * j)

    return products


list1 = [1, 2, 3]
list2 = [10, 100, 1000]
print(two_number_products(list1, list2))
