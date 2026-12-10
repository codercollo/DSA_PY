"""
Contains Duplicate
Given an integer array nums, return true if any value appears at
least twice in the array, and return false if every element is
distinct.
Input: nums = [1,2,3,1]
Output: true

Nested loops gives O(N2) time, a Hash set runs in O(N)
similar to the Hash Map in Two Sum.

"""


def has_Duplicate(nums: list[int]) -> bool:

    # Set Store unique numbers we have already visited
    seen = set()

    for num in nums:
        # If we've seen this number before, its a duplicate
        if num in seen:
            return True

        # Otherwise, record it and keep checking
        seen.add(num)

    return False


nums = [1, 2, 3, 4]
print(has_Duplicate(nums))
