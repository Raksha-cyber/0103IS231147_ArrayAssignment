# 3. Find the Sum of Elements

def sum_elements(arr):
    sum=0
    for i in range(len(arr)):
        sum+=arr[i]
    
    return sum

arr=list(map(int, input("Enter numeric values : ").split()))

print(sum_elements(arr))