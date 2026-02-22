# 33. Find Maximum Difference (j > i)

def Max_difference_Method1(arr):
    max=float("-inf")
    for j in range(len(arr)-1, 0,-1):
        for i in range(len(arr)-1):
            if(arr[j] - arr[i] > max):
                max=arr[j] - arr[i]
    return max

def max_difference_method2(arr):
    min=arr[0]
    max_diff=arr[1] - arr[0]

    for curr in range(1,len(arr)):
        if(arr[curr]-min > max_diff):
            max_diff = arr[curr]-min

        if(arr[curr]<min):
            min = arr[curr]
    return max_diff

arr=list(map(int, input("Enter numeric Values : ").split()))

print(Max_difference_Method1(arr))
print(max_difference_method2(arr))
