import array
a=array.array('i',[1,2,3,4,5])
for i in a:
    print((i), end=" ")
print('\n')    
for i in range(0,len(a)):
  
    print(a[i],end=' ,')

b=array.array('u',['a','c','d','e','f'])
for i in b:
    print((i), end=" ")
print('\n')    
for i in range(0,len(b)):
  
    print(b[i],end=' ,')