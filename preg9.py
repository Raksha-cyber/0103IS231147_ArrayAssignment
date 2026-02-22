# 9. Remove Duplicates from Array: Remove duplicates from the array while maintaining order.

def remove_duplicate(arr):
    res=[]
    for i in range(len(arr)):
        if arr[i] not in res:
            res.append(arr[i])
    return res

arr=list(map(int, input("Enter Numeric values : ").split()))
print(remove_duplicate(arr))