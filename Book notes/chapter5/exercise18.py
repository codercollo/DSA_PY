# 4. Use Big O Notation to describe the time complexity of the following func-
# tion, which accepts an array of strings and prints each string in multiple
# cases:
# def multiple_cases(array)
#   array.each do |string|
#     puts string.upcase
#     puts string.downcase
#     puts string.capitalize
# end
# end

# Ans: This is a linear time O(N) because the input 
# the function takes is proportial to the steps 
# to run the operations.
#
# The loop iterates over the array once while the 
# convertions of cases is one step for each type of case
# thus N + 3 this becomes O(N)

# Ans: The time complexity is O(N), also known as linear time.
#
# This is because the function iterates through the array once,
# performing three operations on each string:
# converting it to uppercase, lowercase, and capitalized form.
#
# If the array contains N strings, the total operations are:
# N * 3 = 3N.
#
# Big O notation ignores constant coefficients, so O(3N)
# simplifies to O(N).
#
# Therefore, the time complexity is O(N), assuming string
# lengths are treated as constant.
# • 3 operations for every element results in an expression of 3N, which simplifies to a Big O notation of O(N).
# • N loop operations plus 3 outside operations creates an expression of N + 3, which simplifies to a Big O notation of O(N).
# • Two nested loops over the same collection result in an expression of N × N, which yields a Big O notation of O(N²).