# 29. Find the Longest Consecutive Sequence: Find the length of the longest consecutive sequence of integers.

def Longest_Consecutive_Sequence(arr):
    set_hash=set(arr)
    longest=0

    for i in range(len(arr)):
        if(arr[i]-1 not in set_hash):
            current= arr[i]
            length=1

            while(current+1 in set_hash):
                length+=1
                current+=1

            if(length>longest):
                longest = length
    return longest

arr=list(map(int, input("Enter Numeric Values : ").split()))

print(Longest_Consecutive_Sequence(arr))