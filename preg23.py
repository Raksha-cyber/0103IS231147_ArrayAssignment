# 23. Maximum Sum Subarray (Kadane's Algorithm)

def Kadane_Algorithm(arr):
    max=float("-inf")
    total=0
    for i in range(len(arr)):
        total+=arr[i]
        if(total>max):
            max=total
        if(total<0):
            total=0

    return max

arr=list(map(int, input("Enter Numeric Values : ").split()))

print(Kadane_Algorithm(arr))