# 16. Check if Two Arrays Are Equal: if two arrays contain the same elements

def is_equal(arr1, arr2):
    if(len(arr1) != len(arr2)):
        return False
    hash_dict={}
    for i in range(len(arr1)):
        hash_dict[arr1[i]] = hash_dict.get(arr1[i], 0)+1

    for j in range(len(arr2)):
        if(arr2[j] not in hash_dict):
            return False
        hash_dict[arr2[j]]-=1
        if(hash_dict[arr2[j]] < 0):
            return False
    else:
        return True
    
arr1=list(map(int, input("Enter Numeric Values : ").split()))
arr2=list(map(int, input("Enter Numeric Values : ").split()))

print(is_equal(arr1, arr2))
