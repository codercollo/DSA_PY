# Returns a small sample containing the first, middlemost
# and last elements from a list.


def sample(array):
    first = array[0]
    middle = array[int(len(array) / 2)]
    last = array[-1]

    return first, middle, last


numbers = [1, 2, 3, 4, 5, 6]
print(sample(numbers))
