"""
I once saw a joke aimed at HR people: “Want to immediately eliminate
the unluckiest people from your hiring process? Just take half of the
resumes on your desk and throw them in the trash.”
If we were to write software that kept reducing a pile of resumes until we
had one left, it might take the approach of alternating between throwing
out the top half and the bottom half. That is, it will first eliminate the top
half of the pile, and then proceed to eliminate the bottom half of what
remains. It keeps alternating between eliminating the top and bottom
until one lucky resume remains, and that’s who we’ll hire
"""

"""
Repeatedly eliminates half of the resumes-alternating between the top half
and bottom half-until only one resume remains

Big O Analysis
- Time Complexity: O(log N)  Logarithmic Time where N is the number of resumes.
- Although there is a while loop it does not step through the list one item at a time
  Instead every iteration cuts the number of remaining resumes in half
- Doubling N adds only 1 additional step to the loop, which is the exact definition of 
  O(log N)  
"""


def pick_resume(resumes):
    eliminate = "top"

    while len(resumes) > 1:
        midpoint = len(resumes) // 2

        if eliminate == "top":
            resume = resumes[midpoint:]
            eliminate = "bottom"

        elif eliminate == "bottom":
            resumes = resumes[:midpoint]
            eliminate = "top"
    return resumes


candidates = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Hank"]
print(pick_resume(candidates))
