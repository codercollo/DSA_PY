# Counts the total number of 1s inside a 2D list (a list of lists)

"""
Big O Analysis:
- Time Complexity: O(N) where N is the total count of all
  numbers across.
- Even though there are nested loops, they dont loop over the same data
  repeadly. The outer loop moves through the sub-lists and the inner
  loop visits each individual number exactly once.
- Because each of the N total numbers is checked only once
  the runtime scales linearly as O(N)

"""


def count_ones(outer_array):
    count = 0

    for inner_array in outer_array:
        for number in inner_array:
            if number == 1:
                count += 1
    return count


grid = [[0, 1, 0, 1], [1, 1, 0, 1], [1, 1, 0, 1]]

print(count_ones(grid))
