# 24. Rearrange Array Alternately: Rearrange an array such that elements alternate between the largest and smallest.

def Rearragne_Array(arr):
    arr.sort()
    left=0
    right=len(arr)-1
    res=[]

    while(left<=right):
        if(left!=right):
            res.append(arr[right])
            res.append(arr[left])
        else:
            res.append(arr[left])
        left+=1
        right-=1
    return res

arr=list(map(int, input("Enter Numeric Values : ").split()))

print(Rearragne_Array(arr))
