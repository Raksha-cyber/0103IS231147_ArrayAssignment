# 31. Find Equilibrium Index: Find an index such that sum of elements on left = sum on right.

def Equilibrium(arr):
    total_sum=0
    for i in range(len(arr)):
        total_sum+=arr[i]

    left_sum=0
    for j in range(1,len(arr)):
        left_sum=left_sum+arr[j-1]
        right_sum=total_sum - left_sum - arr[j]

        if (left_sum == right_sum):
            return arr[j]
    else:
        return None
        
arr=list(map(int, input("Enter Numeric Values : ").split()))

print(Equilibrium(arr))