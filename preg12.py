# 12. Find the Missing Number: Find the missing number in an array of size n containing numbers from 1 to n.

def find_missing_number(arr):
    n=len(arr)
    for i in range(0,n+1):
        if(i not in arr):
            return i
        
arr=list(map(int, input("Enter numeric elements : ").split()))

print(find_missing_number(arr))