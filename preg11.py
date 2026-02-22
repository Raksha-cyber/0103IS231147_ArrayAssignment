# 11. Remove given Element from Array

def remove_element(arr, element):
    for i in range(len(arr)):
        if(arr[i] == element):
            arr.pop(i)
            break
            
    return arr
        
arr=input("Enter elements : ").split()
element=input("Enter element you want to remove : ")

print(remove_element(arr, element))
