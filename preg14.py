# 14. Find Intersection of Two Arrays: Find the common elements between two arrays.

def find_common_element(arr1, arr2):
    n=len(arr1)
    res=[]
    for i in range(n):
        if(arr1[i] in arr2 and arr1[i] not in res):
            res.append(arr1[i])
    return res
arr1=list(map(int, input("Enter Numeric values : ").split()))
arr2=list(map(int, input("Enter numeric values : ").split()))

print(find_common_element(arr1, arr2))