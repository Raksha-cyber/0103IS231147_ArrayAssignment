# 19. Find Subarray with Given Sum.

def SubArray(arr,target):
    res=[]
    for i in range(len(arr)):
        temp=target-arr[i]
        if(temp in arr and arr.index(temp)!=i):
            res.append(arr[i])
            res.append(temp)
            break
    return res

arr=list(map(int, input("Entre Numeric Elemenet : ").split()))
target=int(input("Enter the target value : "))
print(SubArray(arr,target))