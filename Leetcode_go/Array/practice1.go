package array

/*
Two Sum

Given an array of integer nums and an integer target, return
indices of the two numbers such that they add up to the target.
You may assume that each input would have exactly one solution,
and you may not use the same element twice.
You can return the answer in any order.

Input: nums =, target = 9
Output: [0,1]
Explanation: Because nums[0] + nums[1] == 9, we return [0, 1]
*/

/*
Data structure used: Hash Table {map - go , dic - python}
Time Complexity: O(N) - You iterate through the list of N numbers once
and each hash table lookup or insertion takes O(1) average time.
Space Complexity: O(N) - In the worst case, you store up to N - 1
elements in the hash table finding the matching pair.


To solve Two Sum efficiently, use a hash table to trade a small
ammount of memory for instant lookups, dropping the time complexity
from o(N2) to O(N)
*/

func twoSum(nums []int, target int) []int {
	// Dictionary {map stores}
	seen := make(map[int]int)

	for i, num := range nums {
		complement := target - num

		// Check is required partner was already seen
		if prevInex, exists := seen[complement]; exists {
			return []int{prevInex, i}
		}

		// Record current number and index for future lookups
		seen[num] = i

	}

	return nil

}
