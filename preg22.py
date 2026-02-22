# 22. Find All Subarrays

def SubArrays(arr):
    for i in range(len(arr)):
        for j in range(i,len(arr)):
            print(arr[i:j+1])

arr=list(map(int, input("Enter Numeric Values : ").split()))

SubArrays(arr)