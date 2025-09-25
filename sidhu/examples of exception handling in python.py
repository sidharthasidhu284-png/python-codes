#example 1 handling zero division error
try:
    x=10/0
except zero division error:
  print("x cannot divide by zero")
finally:
   print("V progrram ended")

#example 2 multiple exceptions
try:
  num=int("abc")
  result=10/0
except value error:
    print("x invalid number")
except ZeroDivisionError:
    print("x cannot divide by zero")
finally
  print("v done")
  
#example 3 catch any exception
try:
    f=open("data.txt")
except exception as e:
    print("error:",e)
finally:
    print("file handling attempted")