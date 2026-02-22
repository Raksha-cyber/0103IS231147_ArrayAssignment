# 4. Find the Second Largest Element

def Second_largest_element(arr):
    max=arr[0]
    for i in range(len(arr)):
        if(arr[i]>max):
            max=arr[i]
    
    if(max==arr[0]):
        res=arr[1]
    else:
        res=arr[0]
    
    for j in range(len(arr)):
        if(arr[j]<max and arr[j]>res):
            res=arr[j]

    return res

arr=list(map(int, input("Enter Numeric Values : ").split()))

print(Second_largest_element(arr))
