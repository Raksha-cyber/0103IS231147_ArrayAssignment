# 6. Check if Array is Sorted

def is_Sorted(arr,type):
    if(type==1):
        for i in range(1,len(arr)):
            if(arr[i]>=arr[i-1]):
                continue
            else:
                return False
        else:
            return True
        
    if(type==0):
        for j in range(1,len(arr)):
            if(arr[j]<=arr[j-1]):
                continue
            else:
                return False
        else:
            return True

n=int(input("Enter '1' for normal sort checking OR '0' for reverse sort checking : "))
while(n!=0 and n!=1):
    print("Invalid Value!!")
    n=int(input("Enter '1' for normal sort checking OR '0' for reverse sort checking : "))

arr=list(map(int, input("Enter numeric Values : ").split()))

print(is_Sorted(arr,n))