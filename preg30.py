'''30. Product of Array Except Self
Given an array, return a new array where each element is the product of all elements except itself.
Do not use division.

Input: [1,2,3,4]
Output: [24,12,8,6]'''

def product_array(arr):
    n=len(arr)
    res=[1]*n

    prefix=1
    for i in range(n):
        res[i]=prefix
        prefix*=arr[i]

    suffix=1
    for j in range(n-1,-1,-1):
        res[j]*=suffix
        suffix*=arr[j]

    return res

arr=list(map(int, input("Enter Numeric Values : ").split()))

print(product_array(arr))
        