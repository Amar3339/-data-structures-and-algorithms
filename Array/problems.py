# finding greatesd  num in array 
def bigger(arr):
    big=arr[0]
    for num in arr:
        if  num>big:
            big=num
    return big
print(bigger([1,2,3,4,5,6,8,3]))            
            