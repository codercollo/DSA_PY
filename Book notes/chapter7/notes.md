# Chapter 7: Big O in Everyday Code – Notes Summary

## 1. Purpose of Big O Analysis

- Big O measures how an algorithm's running time grows as the input size increases.
- The first step in optimization is understanding your code's current efficiency.
- O(N²) and higher generally indicate slower algorithms that may need optimization.
- Big O focuses on the worst-case scenario.
- Constants are ignored because they become less significant as input grows.

## 2. Key Big O Examples

| Complexity | Meaning          | Example                          |
| ---------- | ---------------- | -------------------------------- |
| O(1)       | Constant time    | Accessing specific array indexes |
| O(N)       | Linear time      | Looping through an array         |
| O(N²)      | Quadratic time   | Two nested loops                 |
| O(N³)      | Cubic time       | Three nested loops               |
| O(2ᴺ)      | Exponential time | Generating all combinations      |

## 3. Important Code Examples

Mean Average of Even Numbers – O(N)

- Iterates through every array element.
- Checks whether each number is even.
- Even numbers update the sum and count.
- Worst case: 3N + 3 steps.
- Drop constants → O(N).

Word Builder – O(N²) / O(N³)

- Two nested loops → N × N = O(N²).
- Three nested loops → N × N × N = O(N³).
- Each additional nested loop increases complexity significantly.

Array Sample – O(1)

- Retrieves the first, middle, and last elements.
- Takes the same number of steps regardless of array size.
- Therefore, constant time.

Average Celsius Reading – O(N)

- First loop converts Fahrenheit readings to Celsius.
- Second loop calculates their sum.
- Two separate loops: N + N = 2N.
- Drop constants → O(N).

Clothing Labels – O(N)

- Outer loop processes N clothing items.
- Inner loop always runs exactly 5 times (constant).
- Total: 5N steps.
- Drop constants → O(N).

Count the Ones – O(N)

- Uses nested loops to process an array of arrays.
- The inner loop processes each number exactly once.
- N represents the total number of numbers, not the number of inner arrays.
- Therefore, O(N).

Palindrome Checker – O(N)

- Compares characters from opposite ends of a string.
- Only processes half the string (N/2).
- Drop constants → O(N).

Get All the Products – O(N²)

- Multiplies every number by the numbers after it.
- Inner loop runs fewer times with each iteration.
- Total steps: N + (N−1) + (N−2) + ... + 1.
- This equals approximately N²/2.
- Drop constants → O(N²).

## 4. Multiple Datasets – O(N × M)

When an algorithm processes two separate arrays using nested loops:

- N = number of elements in the first array.
- M = number of elements in the second array.
- Total operations = N × M.
- Complexity = O(N × M).

Important: Don't combine the two arrays into one N value because their sizes can differ significantly.

## 5. Exponential Complexity – O(26ᴺ)

The password example generates every possible combination of letters.

- There are 26 possible letters.
- A 1-character string has 26 combinations.
- A 2-character string has 26² combinations.
- A 3-character string has 26³ combinations.
- N represents the string length.

Therefore, complexity = O(26ᴺ).

- Every time N increases by 1, the number of combinations multiplies by 26.
- Exponential algorithms become extremely slow as input grows.
- Even O(2ᴺ) can become slower than O(N³).

## 6. Most Important Rules to Remember

1. One loop over N elements: O(N).
2. Two nested loops over N elements: O(N²).
3. Three nested loops over N elements: O(N³).
4. Separate loops: Add their complexities (N + N = 2N → O(N)).
5. Nested loops with a constant inner loop: O(N), not O(N²).
6. Accessing specific array indexes: O(1).
7. Processing half the input: O(N/2) → O(N).
8. Two different datasets: O(N × M).
9. Generating every possible combination: Often exponential, such as O(2ᴺ) or O(26ᴺ).

## 7\. Key Takeaways

- Nested loops do not automatically mean O(N²). Always check how many times each loop runs.
- Big O ignores constants and focuses on how complexity grows.
- Separate loops are added; nested loops are multiplied.
- Always identify what N represents before calculating complexity.
- Exponential algorithms are extremely inefficient for large inputs.
- Understanding time complexity helps identify which parts of code need optimization.

Main lesson: Always analyze how the number of operations grows with the input size, rather than simply counting the number of loops.
