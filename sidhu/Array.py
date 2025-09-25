#array

#example:create integal arrays
import array
number=array.array('i',[1,2,3,4,5])
print(number)

#example:create float array
import array
floats=array.array('f',[1.1,2.2,3.3])
print(floats)

#operations on arrays
#accessing element (indexing)
import array
nums=array.array('i',[10,20,30,40,50])
print(num[0]) 
print(nums[2]) 

#slicing arrays
import array
nums=array.array('i',[10,20,30,40,50])
print(nums[1:4])
print(nums[::-1])

#3 adding element
import array
nums=array.array('i',[1,2,3])
nums.append(4) 
print(nums)  

#insert at specific index .inser(index,value)
nums.insert(1,10)
print(nums)

#4.removing element
nums.remove(10)
print(nums)

#remove element
del nums[0]
print(nums)
