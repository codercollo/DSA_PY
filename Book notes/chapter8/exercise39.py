"""
Write a function that returns the intersection of two arrays. The intersection is a
third array that contains all values contained within the first two arrays. For example,
the intersection of   [1, 2, 3, 4, 5] and [0, 2, 4, 6, 8] is [2, 4].  Your function should
have a complexity og O(N).

"""


def array_intersection(array_1, array_2):
    seen = {}  # Hash table

    result_array = []

    for num in array_1:
        seen[num] = True

    for num in array_2:
        if num in seen:
            result_array.append(num)

        return result_array


print(array_intersection([1, 2, 3, 4, 5], [0, 2, 4, 6, 8]))
