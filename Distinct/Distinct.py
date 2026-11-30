def solution(A):
    values = [] #create an empty array
    for i in A:
        if i not in values: #if the values aren't in the array then add it
            values.append(i)
    return len(values) #returns the length of array of only 1 copy per value

def main():
    test = [1,1,1,2,2,3]
    print(solution(test))

if __name__ == "__main__":
    main()