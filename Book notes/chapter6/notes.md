# Chapter 6: Optimizing for Optimistic Scenarios

### 1. Insertion Sort

- Sorting algorithm that builds a sorted section one element at a time.
- Removes the current element (`temp_value`), shifts larger elements to the right, and inserts it into its correct position.
- Repeats until the entire array is sorted.

Main steps:

1. Remove the current value and store it in `temp_value`.
2. Compare it with values to its left.
3. Shift larger values one position right.
4. Insert `temp_value` into the gap.
5. Repeat for all remaining elements.

Example:\
`[4, 2, 7, 1, 3]` → `[1, 2, 3, 4, 7]`

### 2. Insertion Sort Implementation (Python)

```
def insertion_sort(array):    for index in range(1, len(array)):        temp_value = array[index]        position = index - 1        while position >= 0:            if array[position] > temp_value:                array[position + 1] = array[position]                position -= 1            else:                break        array[position + 1] = temp_value    return array
```

- `temp_value`: Stores the element being inserted.
- `position`: Tracks elements to the left.
- `while`: Compares and shifts larger elements.
- `break`: Stops shifting when a smaller element is found.
- `array[position + 1]`: Inserts the temporary value into the correct position.

### 3. Insertion Sort Efficiency

Four types of steps:

- Comparisons: Comparing elements with `temp_value`.
- Shifts: Moving larger elements one position right.
- Removals: Temporarily removing an element.
- Insertions: Placing the element into its correct position.

Worst-case comparisons:

\\[ 1+2+3+\cdots+(N-1)\approx N^2/2 \\]

Worst-case total:

\\[ N^2/2\text{ comparisons}+N^2/2\text{ shifts} \\]

Adding removals and insertions gives:

\\[ N^2+2N-2 \\]

Therefore, worst-case efficiency is O(N²).

### 4. Big O: Highest-Order Rule

- When adding different orders of N, keep only the highest order.
- Lower-order terms become insignificant as N grows.
- Constants are also ignored.

Example:

\\[ N^4+N^3+N^2+N=O(N^4) \\]

Similarly:

\\[ N^2+2N-2=O(N^2) \\]

### 5. Best, Average and Worst Cases

Algorithm performance depends on the input data.

| Scenario     | Insertion Sort | Explanation                                             |
| ------------ | -------------- | ------------------------------------------------------- |
| Best case    | O(N)           | Already sorted; one comparison per pass, no shifts.     |
| Average case | O(N²)          | Approximately half the possible comparisons and shifts. |
| Worst case   | O(N²)          | Reverse sorted; maximum comparisons and shifts.         |

Important: Average-case performance matters because randomly ordered data is more common than perfectly sorted or reverse-sorted data.

### 6. Insertion Sort vs Selection Sort

| Scenario     | Selection Sort | Insertion Sort |
| ------------ | -------------- | -------------- |
| Worst case   | N²/2           | N²             |
| Average case | N²/2           | N²/2           |
| Best case    | N²/2           | N              |

Key differences:

- Selection Sort performs the same number of comparisons regardless of input order.
- Insertion Sort can terminate each pass early when it encounters a smaller element.
- Insertion Sort is significantly faster for already or mostly sorted data.
- Selection Sort is faster for reverse-sorted data.
- For randomly ordered data, both perform similarly.

Lesson: The best algorithm depends on the nature of the input data, not just its worst-case Big O.

### 7. Practical Example: Array Intersection

Intersection: Finding values that exist in both arrays.

Example:

```
[3, 1, 4, 2]
[4, 5, 3, 6]

// Result: [3, 4]
```

Initial implementation:

```
function intersection(firstArray, secondArray) {
    let result = [];

    for (let i = 0; i < firstArray.length; i++) {
        for (let j = 0; j < secondArray.length; j++) {
            if (firstArray[i] == secondArray[j]) {
                result.push(firstArray[i]);
            }
        }
    }

    return result;
}
```

- Uses nested loops to compare every element against every other element.
- For two arrays of N elements, comparisons = N².
- Time complexity = O(N²).
- If arrays have different sizes N and M, complexity = O(N × M).

Optimization using `break`:

```
function intersection(firstArray, secondArray) {
    let result = [];

    for (let i = 0; i < firstArray.length; i++) {
        for (let j = 0; j < secondArray.length; j++) {
            if (firstArray[i] == secondArray[j]) {
                result.push(firstArray[i]);
                break;
            }
        }
    }

    return result;
}
```

- Once a match is found, `break` terminates the inner loop.
- Avoids unnecessary comparisons because the matching value has already been found.
- Worst case remains O(N²), when there are no shared values.
- Best case requires only N comparisons when arrays are identical.
- Average-case performance falls between O(N) and O(N²).

### Key Takeaways

1. Analyze all scenarios: Consider best, average and worst cases when evaluating algorithms.
2. Worst-case Big O isn't everything: Two algorithms with the same Big O can perform differently depending on input.
3. Insertion Sort adapts to input: It performs exceptionally well on already or mostly sorted data.
4. Highest-order rule: Ignore constants and lower-order terms when calculating Big O.
5. Average case matters: It often represents real-world algorithm performance better than extreme scenarios.
6. Early termination optimizes algorithms: Use mechanisms like `break` to avoid unnecessary iterations.
7. Choose algorithms based on input characteristics: The best algorithm depends on the data it processes.
