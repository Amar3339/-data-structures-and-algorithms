import numpy as np
arr=np.array([[10,20,30],[40,50,60],[70,80,90],[1,2,3]])
print(arr[1:4])#means print rows from one to four 
print(arr[1,2]) #means first select 2nd colum from 1st row 
print(arr[2,1])
print(arr[-1]) #last row only
print(arr[0:3,2:3])#means o to 3rdrow ( 3 is exclusive )give values of  column number 2
print(arr[0:2,])
print("only column ", arr[:,1:3]) 