# 26. Find Peak Element: A peak element is greater than its neighbors. Find one such element.

def peak_element(arr):
    for i in range(1,len(arr)-1):
        if(arr[i]>arr[i-1] and arr[i]>arr[i+1]):
            return arr[i]
        
arr=list(map(int, input("Enter Numeric Elements : ").split()))

print(peak_element(arr))