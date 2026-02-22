# 25. Find Majority Element: Find the element that appears more than n/2 times.

def majority_elements(arr):
    sum=0
    temp=arr[0]
    for i in range(len(arr)):
        if(arr[i]==temp):
            sum+=1
        else:
            sum-=1
        if(sum==0):
            sum+=1
            temp=arr[i]
    return temp

arr=list(map(int, input("Enter Numeric Values : ").split()))

print(majority_elements(arr))