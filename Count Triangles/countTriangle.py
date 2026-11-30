def solution(A):
    # Count how many groups of 3 sticks can make a triangle
    A.sort()  # put the sticks in order from shortest to longest
    count = 0
    for i in range(len(A) - 2):  # pick the first stick
        k = i + 2
        for j in range(i+1, len(A) - 1):  # pick the second stick
            # keep going while the third stick is still short enough to work
            while k < len(A) and A[i] + A[j] > A[k]:
                k += 1
            # add up all the third sticks that work with this pair
            count += k - j - 1
    return count

def main():
    test = [10, 2, 5, 1, 8, 12]
    print(solution(test))

if __name__ == "__main__":
    main()
