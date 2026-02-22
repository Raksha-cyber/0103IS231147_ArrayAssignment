# 28. Sort an Array of 0s, 1s, and 2s: Sort an array consisting of only 0s, 1s, and 2s.

def sort(arr):
    i=0
    j=len(arr)-1
    k=0
    while(k<j):
        if(arr[k]==0):
            arr[k], arr[i] = arr[i], arr[k]
            k+=1
            i+=1
        elif(arr[k]==1):
            k+=1
        else:
            arr[k], arr[j] = arr[j], arr[k]
            j-=1


arr=list(map(int,input("Enter Numeric Values : ").split()))

sort(arr)
print(arr)