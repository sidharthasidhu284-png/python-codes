 #check if an Element exists 
 
fruits=['apple','banana','mango']
 if'grapes in fruits:
    print("Grapes are in the list")
    
  else:
    print("Grapes are not in the list")     
                                                  
    
 #taple indexing
    fruits=('apple','banana','mango','grapes','orange')
    print(fruit[0])
    print(fruits[2])
    print(fruits[-1])
    print(fruits[-2])
    print(fruit[1:3]) 
    #slice from begining up to index 3
    print(fruit[:3]) 
    #slice from index 2 to end
    print(fruit[2:])                                                                                                                                        
    #step silicing:every second element
    print(fruits[::2]) 
    #reverse tuple
    print(fruits[::-1])
    
#count method 
.count() 
 Example:
number=[1,2,3,2,1,2]
count_2=number.count(2)
 print(count_2)
   
   
 #index method
.index()
Example:
fruits=('apple','banana','mango','apple')
 index_apple=fruits.index('apple')
  print(index_apple)  
  
  3.set
  Examples:
  unique_numbers={1,2,3,4,2,1}
  print(unique_numbers)
  
  #Adding elements
  unique_numbers.add(5)
  print(unique_numbers)
  
  #Removing elements
  unique_numbers.remove(2)
  print(unique_numbes)
  

4.Dictionary
Examples 
  student={
      'name':'john',
      'age':20,
      'grade':'A',
  }  
  print(student)

#Access value of by key
print(student['name'])

#Add new key value
student['course']='cs'
print(student)

