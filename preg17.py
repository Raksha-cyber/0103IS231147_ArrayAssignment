# 17. Find the Leader Elements: An element is a leader if it is greater than all elements to its right.

def leaders(arr):
    i=len(arr)-1
    j=len(arr)-1
    res=[]
    output=[]
        
    while(i>=0):
        if(i == len(arr)-1):
            res.append(arr[i])
            i-=1
        elif(arr[i]>=arr[i+1]):
            if(arr[i]>=arr[j]):
                res.append(arr[i])
                i-=1
            else:
                i-=1
        else:
            if(arr[i+1]>=arr[j]):
                j=i+1
                    
            i-=1
        
    for i in range(len(res)-1,-1,-1):
        output.append(res[i])
    return output

arr=list(map(int, input("Enter NUmeric elements : ").split()))

print(leaders(arr))