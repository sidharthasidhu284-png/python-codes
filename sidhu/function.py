
#funtions
#syntax:
def functions name():
 print("hello;world!")

#example
def greet:()
  print("welcome to python functions")
greet()
#passing parameters and arguments
#example
def greet_user(name)
  print("hello:",name)
 greet_user("hero")
 
 #function arugment type
 #example
 def add (a,b):
   print("sum is:",a+b)
   add(5,10)
     
#keyword argument
#example
def introduce (name.age):
  print("my name is {name}and I am {age}years old.")
  introduce(age=29,name="hero")
    
#default arugment
#example
def greet(name="guest"):
  print("hello",name)
 greet()
 greet("ram")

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
    