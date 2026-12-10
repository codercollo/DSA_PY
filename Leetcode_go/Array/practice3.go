package array

/*
Contains Duplicate
Given an integer array nums, return true if any value appears at
least twice in the array, and return false if every element is
distinct.
Input: nums = [1,2,3,1]
Output: true

Nested loops gives O(N2) time, a Hash set runs in O(N)
similar to the Hash Map in Two Sum.

*/

func has_Duplicate(nums []int) bool {

	seen := make(map[int]bool)

	for num := range nums {

		if _, exists := seen[num]; exists {
			return true
		}

		seen[num] = true
	}

	return false
}
