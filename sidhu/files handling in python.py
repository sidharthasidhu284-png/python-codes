#files handling in python
#example
f=open("data.txt","w")
f.write("hello,python!/")
f.close()

#list of string to the File 
f=open("data.txt","w")
f.writelines(["line1/n","line2/n","line3/n"])
f.close()

#reading data from a file
f=open("data.txt","r")
print(f.read())
print(f.read(5))

#reads one line at a time
f=open("data.txt","r")
print(f.readline())
print(F.raedline())
f.close

#reads all lines and returns a list
f=open("data.txt","r")
lines=f.readlines()
print(lines)
f.close
 
 #random access file operates
 #example
 f=open("data.txt","r")
 print(f.read(5))
 print("pointer at:",f.tell())
 f.seek(0)
 print(f.read(5))
 f.close()