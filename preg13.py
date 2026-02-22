# 13. Find Duplicates in an Array

def find_duplicates(arr):
    res=[]
    hash_dict={}
    for i in range(len(arr)):
        if(arr[i] not in hash_dict):
            hash_dict[arr[i]] = 1
        else:
            hash_dict[arr[i]] += 1
        
    for key, val in hash_dict.items():
        if(val>1):
            res.append(key)

    return res

arr=input("Enter element : ").split()

print(find_duplicates(arr))