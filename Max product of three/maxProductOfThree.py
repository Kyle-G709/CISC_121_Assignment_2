def solution(A):
    A.sort()  # put the numbers in order from smallest to biggest
    n = len(A)
    
    top_three = A[n-1] * A[n-2] * A[n-3] # multiply the three biggest numbers
    
    other_case = A[0] * A[0] * A[n-1] # multiply the smallest numbers (two negatives equal positive) with the biggest number
    return max(top_three, other_case) # return the bigger one of the 2

