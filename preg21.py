# 21. Find the Kth Smallest Element

def Kth_smallestElement(arr,k):
    arr.sort()
    return arr[k-1]


arr=list(map(int,input("Enter Numeric Value : ").split()))
k=int(input("Enter Kth number : "))
print(Kth_smallestElement(arr,k))