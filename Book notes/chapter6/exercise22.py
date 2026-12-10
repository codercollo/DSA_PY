# The following function checks whether an array of numbers contains a
# pair of two numbers that add up to 10.
#
# function twoSum(array) {
#      for (let i = 0; i < array.length; i++) {
#         for (let j = 0; j < array.length; j++) {
#           if (i !== j && array[i] + array[j] === 10) {
#       return true;
#         }
#     }
# }
#       return false;
# }
# What are the best-, average-, and worst-case scenarios? Then, express
# the worst-case scenario in terms of Big O Notation.
#
# The best case scenario is when the array has sorted elements  here the first search 
# is  
# are done only 
# The worst case scenario is when the array has unsorted elements
#
# Ans:
# Two Sum 
# 
# Best case:
# The first pair examined (indicates 0  and 1) adds up to 10.
# The function immediately returns true after one successful match.
#
# Average case:
# A matching pair is found somewhere during the nested loops.
# The function stops early, avoiding the remaining comparison.
#
# Worst case:
# No two distinct elements add up to 10
# Both loops run completely, resulting in N2 comparisons
#
# Big O:
# O(N2) Quadratic time complexity
# The nested loops examine up to N * N paires
