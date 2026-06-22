from numpy import *
# this is hetrogenous and for multi dimension .ex=1,2,3,a,b,c,9.0etc
a=array([1,3,3,4,5,5,67,8,9])
for i in a:
    print(i,end=' ')
 
print('/n')
a=zeros(10)
print(a) 

b=ones(10)
print(b)
c=full(10,5)
print(c)
