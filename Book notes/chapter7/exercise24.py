# Calculate the mean average of all even numbers
# in a list.


def average_of_even_numbers(array):
    sum_of_evens = 0.0
    count_of_even_numbers = 0

    for number in array:
        if number % 2 == 0:
            sum_of_events += number
            count_of_even_numbers += 1

    return sum_of_evens / count_of_even_numbers


numbers = [1, 2, 3, 4, 5, 6]
print(average_of_even_numbers(numbers))


"""
Big O Analysis:
- Time Complexity: O(N), where N is the number of elements in the array
- Worst case (all even numbers): 3N + 3 steps (3 steps per loop + 3 steps outside)
- Best case (all even numbers):  N + 3 steps (1 check per loop + 3 steps outside)

"""
