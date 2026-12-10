"""
Returns the product of every unique combination of
two numbers in a list.

Big O Analysis:
- Time Complexity: O(N2) where N is the number of items in the array
- The outer loop run N-1 times, while the inner loop at i + 1
- and shrinks each round : (N-1)+(N-2)+... + 1 = N2 / 2 steps.
- Even though it runs roughly half as many  steps as a full N*N grid
- Big O drops the '/2' constant, thus O(N2)

- Starting the inner loop at 'i + 1' is the cleanest way
  to avoid multiplying a number by itself or repeating pairs
  in reverse order
"""


def two_number_products(array):

    products = []

    # Outer loop stops one element before the end (len(array) - 1)
    for i in range(len(array) - 1):
        # Inner loop always begins one index to the right of i
        for j in range(i + 1, len(array)):
            products.append(array[i] * array[j])
    return products


print(two_number_products([1, 2, 3, 4, 5]))


# store
# product_array = []

# # iterate the array get the index
# for i in range(len(array)):
#     for j in range(len(array)):
#         if i == j:
#             newlist = array[i] * array[j]
#             product_array.append(newlist)
#         else:
#             return

# iterate the array get the value

# compare the index and value if not done then do product
# if done dont product
