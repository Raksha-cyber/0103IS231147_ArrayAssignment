# 1. Reverse an Array

def reverseArray(arr):
    reversed=[]
    for i in range(len(arr)-1,-1,-1):
        reversed.append(arr[i])
    return reversed

arr=input("Enter elements of the array : ").split()
print(reverseArray(arr))