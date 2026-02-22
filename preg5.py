# 5. Count Frequency of Elements

def count_frequency(arr):
    frequency={}

    for i in range(len(arr)):
        if(arr[i] in frequency):
            frequency[arr[i]]+=1
        else:
            frequency[arr[i]] = 1
        
    return frequency


arr=input("Enter elements of the array : ").split()

print(count_frequency(arr))