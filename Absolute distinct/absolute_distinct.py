def solution(A):
    values = [] #create an empty array
    for i in A:
        n = abs(i)
        if n not in values: #if the absolute value of an element is not in the array add it
            values.append(n)
    return len(values) #return the length/the number of distinct values

def main():
    test = [-5,-3,-1,0,3,6]
    print(solution(test))

if __name__ == "__main__":
    main()