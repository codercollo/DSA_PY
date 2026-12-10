# Generates size labels (1 to 5) for a list of clothing items.

"""
Big O Analysis:
-  Time Complexity: O(N), where N is the number of clothing items.
-  Although there is a nested loop, the inner loop runs a fixed
-  constant 5 times regardless of how large N gets
-  Total steps = N (outer loop) * 5 (inner loop) = 5N steps
- Thus O(5N) to O(N)
"""


def mark_inventory(clothing_items):
    clothing_options = []

    for item in clothing_items:
        for size in range(1, 6):
            clothing_options.append(item + "size" + str(size))
    return clothing_options


shirts = ["Purple Shirts", "Green Shirts"]
print(mark_inventory(shirts))
