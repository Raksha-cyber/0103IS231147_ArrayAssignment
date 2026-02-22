# 18. Move Zeroes to End: Move all zeroes in an array to the end while maintaining the order of non-zero elements.

def move_zeroes(arr):
    j = 0  

    for i in range(len(arr)):
        if arr[i] != 0:
            arr[j], arr[i] = arr[i], arr[j]
            j += 1

    return arr
        

arr=list(map(int, input("Enter Numeric Values : ").split()))

move_zeroes(arr)
print(arr)

