# 32. Find Maximum Product Pair: Find two elements whose product is maximum.

def Maximum_product(arr):
    max1 = float("-inf")
    max2 = float("-inf")

    min1 = float("inf")
    min2 = float("inf")

    for i in range(len(arr)):
        if(arr[i]>max1):
            max2 = max1
            max1 = arr[i]
        elif (arr[i]>max2):
            max2 = arr[i]

        if(arr[i]<min1):
            min2 = min1
            min1 = arr[i]
        elif(arr[i]<min2):
            min2 = arr[i]

    if(max1*max2 > min1*min2):
        return [max1, max2]
    else:
        return[min1, min2]
arr=list(map(int, input("Enter Numeric Values : ").split()))

print(Maximum_product(arr))