# 27. Find the First Missing Positive: Find the smallest positive integer missing in the array.

def First_Missing_PositiveInteger(arr):
    x=1
    missing=0
    set_hash=set(arr)
    while(missing==0):
        if(x in set_hash):
            x+=1
        else:
            missing=x
    return missing

arr=list(map(int, input("Enter nueric Values : ").split()))

print(First_Missing_PositiveInteger(arr))
            