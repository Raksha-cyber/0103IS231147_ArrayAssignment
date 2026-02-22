# 7. Rotate Array by k Positions: Rotate the array to the right by k positions.

def Rotate_array_method1(arr,k):
    k=k%len(arr)

    for i in range(k):
        temp=arr[-1]
        for j in range(len(arr)-2,-1,-1):
            arr[j+1] = arr[j]
        arr[0] = temp

    return arr

def rotate_array_method2(arr,k):
    n=len(arr)
    k=k%n
    reverse(arr,n-k,n-1)
    reverse(arr,0,n-k-1)
    reverse(arr,0,n-1)


def reverse(arr,left,right):
    while(left<right):
        arr[left], arr[right] = arr[right], arr[left]
        left+=1
        right-=1
k=int(input("How many elements you want to move : "))

arr1=list(map(int, input("Enter Numeric Value : ").split()))
Rotate_array_method1(arr1,k)
print(arr1)

arr2=list(map(int, input("Enter Numeric Value : ").split()))
rotate_array_method2(arr2,k)
print(arr2)