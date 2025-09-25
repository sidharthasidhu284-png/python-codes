#example of local vs global variables
#global
 x=100
 def func():
     #local variable
    y=50
 print("inside functions,x=",x) #access global
 print("inside functions,y=",y)#access locl func()
 print("outside function,x=",x)
 print(y)
 (name error),because y is local
