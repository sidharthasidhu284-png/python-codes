#no 1
n1=int(input("enter first number"))
n2=int(input("enter second number"))
def mul_number(a,b):
    return a*b
result=mul_number(n1,n2)
print(result)

#no 2
n=int(input('enter number'))
def is_even(num):
    if num%2==0:
        orint("even")
    else:
        print("odd")
is_even(n)

#no 3
n1=int(input("enter number"))
def factorial(n):
    result=1
    for i in range(1,n+1):
        result*=i
    return result
print(factorial(n1))

#no 4
n1=int(input("enter first number"))
n2=int(input("enter second number"))
n3=int(input("enter third number"))
def largest_of_three(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
         return b 
    else:ddryry
        return c
print(largest_of_three(n1,n2,n3))

#no 5 reverse sting(S)
str=input("enter sring")
def reverse_string(S):
    return s[::-1]
print(reverse_string(str))

#no 6;
def count_vowels(world):
    vowels="aeiouAEIOU"
    count=0
    for char in word:
        if char in vowels:
            count+=1
    return count
Print(count_vowels("programming"))
      
      