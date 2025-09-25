#example for int data type
val1 = int(input("Enter val1: "))
val2 = int(input("Enter val2: "))
print("val1 + val2 = ",val1 + val2) # addition
print("val1 - val2 = ",val1 - val2) # subtraction
print("val1 * val2 = ",val1*val2)   # multiplication
print("val1 / val2 = ",val1/val2)   # division


#example for flaot data type
val1 = float(input("Enter val1: "))
val2 = float(input("Enter val2: "))
print("val1 + val2 = ",val1 + val2) # addition 
print("val1 - val2 = ",val1 - val2) # subtraction
print("val1 * val2 = ",val1*val2)   # multiplication
print("val1 / val2 = ",val1/val2)   # division


#Example for string data type
#concatenation of two string
first_name = input("Enter First Name: ")
last_name = input("Enter Last Name: ")
print("Full Name: ", first_name + " " + last_name)

# String Repeatation
print("Repeated Name: ", first_name * 3)

# string slicing       
print("Sliced Name ( first 2 chars): ", first_name[:2])

# string length 
print("Length of string: ", len(first_name))

# string conversion
print("String to upper case: ", first_name.upper())
print("String to lower case: ", last_name.lower())

#Swap Case
print("String Swap Case: ", last_name.swapcase())    
