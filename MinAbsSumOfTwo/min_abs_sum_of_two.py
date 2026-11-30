def solution(A):
    min = abs(A[0] + A[1])  # start with the first pair as the best so far
    for i in range(len(A)):  # pick the first number
        for j in range(i + 1, len(A)):  # pick the second number
            test = abs(i + j) #add and take the absolute value
            if test < min:  # test if its smaller than our smallest value
                min = test

    return min

def main():
    test = [1,4,-3]
    print(solution(test))

if __name__ == "__main__":
    main()
