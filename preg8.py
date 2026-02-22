# 8. Find Pair with Given Sum: Find a pair of elements that adds up to a target sum.

def find_target_sum(arr,target):
    for i in range(len(arr)):
        remain=target - arr[i]

        if(remain in arr and remain!=arr[i]):
            return (arr[i], remain)
        else:
            continue
    else:
        return None
    
arr=list(map(int, input("Enter numeric values : ").split()))
target=int(input("Enter Target Value : "))

print(find_target_sum(arr,target))