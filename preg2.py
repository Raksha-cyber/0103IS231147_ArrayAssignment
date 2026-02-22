# 2. Find the Maximum & Minimum Element

def maximum_element(arr):
    max=arr[0]
    for i in range(1,len(arr)):
        if(arr[i]>max):
            max=arr[i]
    
    return max

def minimum_element(arr):
    min=arr[0]
    for i in range(1,len(arr)):
        if(arr[i]<min):
            min=arr[i]
    
    return min

arr=list(map(int, input("Enter numeric value : ").split()))

print("maximum element : ", maximum_element(arr))
print("minimum element : ", minimum_element(arr))