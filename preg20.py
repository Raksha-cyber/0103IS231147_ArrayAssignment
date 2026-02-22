# 20. Rotate Array to the Left by k Positions

def rotate_array(arr,k):
    n=len(arr)
    k=k%n
    reverse(0,k-1,arr)
    reverse(k,n-1,arr)
    reverse(0,n-1,arr)


def reverse(left, right, arr):
    while(left < right):
        arr[left], arr[right] = arr[right], arr[left]
        left+=1
        right-=1

arr=list(map(int,input("Enter Numeric Value : ").split()))
k=int(input("Enter the positions you want to move : "))
rotate_array(arr,k)
print(arr)