.#problems

num1=float(input("enter the first number:,"))
num2=float(input("enter the second number:,"))
print("adddition:", num1+num2)
print("substraction:", num1-num2)
print("multiplication:", num1*num2)
 
 if num2=0:
     print("division:" num1/num2)
     print("floor division:", num1//num2)
     print("modulus:", num1%num2)
 else:
     print("division,floor division,and modulus not possible(division by zero)")
     
#no 3
num1=int(input("enter first number:,"))
num2=int(Input("enter second number:,"))
if num1==num2:
    print("the two numbers are equal.")
else:
    print("the two numbers are not equal.")
    
#no 4
def reverse_array(arr):
    n=len(arr)
    for i in range(n//2):
        arr[i],arr[n-i-1]=arr[n-i-1],arr[i]
    return arr

#no 5
a=np.array([[1,2],[3,4]])
b=np.array([[5,6],[7,8]])

#no 6
import numpy as hp
a=np.arrange(20)
b=a