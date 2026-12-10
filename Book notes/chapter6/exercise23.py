# 4. The following function returns whether or not a capital “X” is present
# within a string.
#
# function containsX(string) {
#    foundX = false;
#    for(let i = 0; i < string.length; i++) {
#          if (string[i] === "X") {
#            foundX = true;
#     }
#  }
#      return foundX;
# }
# What is this function’s time complexity in terms of Big O Notation?
# Then, modify the code to improve the algorithm’s efficiency for best- and
# average-case scenarios.

# This is a linear time as the N input is propotional 
# to the steps required to iterate over/ pass through the 
# elements. thus O(N)

# Ans:
# Original time complexity
# O(N) Linear time complexity
# The function checks every character, even after finding X.
#
# Optimized Implementation
# function containsX(string) {
#   for (let i  = 0; i < string.length; i++) {
#     if (string[i] === "X" ) {
#       return True
#     }
#   }
#   return False
# }
#
# Best case:
# O(1) - X is the first character, so function returns immediately
# 
# Average case:
# O(N) The function may find X somewhere in the string.
# avoiding unnecessary checks after finding it.
#
# Worst case:
# O(N) X is absent or is the final character
# The entire string must be checked.