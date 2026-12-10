# Word Builder

"""
Collects every combination of two-character strings from
a list of characters.

Big O Analysis:
- Time Complexity: O(N2) where N is the number of characters in the array.
- The outer loop runs N times and for each iteration, the inner loop also
- runs N times (N * N = N2 steps)
- Nested loops over the same dataset are the classic O(N2)
"""


def word_builders_2_chars(array):
    collection = []

    for i in range(len(array)):
        for j in range(len(array)):
            if i != j:
                collection.append(array[i] + array[j])
    return collection


"""
Collects every combination of three-character strings from 
a list of characters.

Big O Analysis:
- Time Complexity: O(N3), where N is the number of characters in the array.
- Three nested loops each running N times results in N * N * N = N3 steps. 
- As input size grows, O(N3) slows down dramatically compared to O(N2)
"""


def word_builders_3_chars(array):
    collection = []

    for i in range(len(array)):
        for j in range(len(array)):
            for k in range(len(array)):
                if i != j and j != k and i != k:
                    collection.append(array[i] + array[j] + array[k])
    return collection


chars = ["a", "b", "c", "d"]

print("2-character combinations O(N2)")
print(word_builders_2_chars(chars))

print("\n3-character combinations O(N3)")
print(word_builders_3_chars(chars))
