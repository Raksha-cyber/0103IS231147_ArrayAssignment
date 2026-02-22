# 15. Find Union of Two Arrays

def array_union(arr1, arr2):
    res=[]
    for i in range(len(arr1)):
        if(arr1[i] not in res):
            res.append(arr1[i])
    
    for j in range(len(arr2)):
        if(arr2[j] not in res):
            res.append(arr2[j])
    
    return res

arr1=list(map(int, input("Enter Numeric Values : ").split()))
arr2=list(map(int, input("Enter numeric values : ").split()))

print(array_union(arr1, arr2))