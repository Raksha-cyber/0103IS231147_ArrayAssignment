# 10. Merge Two Sorted Arrays

def merge(arr1, arr2):
    x=0
    y=0
    n=len(arr1)
    m=len(arr2)
    res=[]
    while(x<n and y<m):
        if(arr2[y]>=arr1[x]):
            res.append(arr1[x])
            x+=1
        else:
            res.append(arr2[y])
            y+=1
    while(x<n):
        res.append(arr1[x])
        x+=1
    while(y<m):
        res.append(arr2[y])
        y+=1
    
    return res

nums1=list(map(int, input("Enter numeric elements in sorted manner for Array 1 : ").split()))
nums2=list(map(int, input("Enter numeric elements in sorted manner for Array 2 : ").split()))

print(merge(nums1, nums2))