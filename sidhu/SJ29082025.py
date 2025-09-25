num=20

# 1 tab space = 4 normal spaces
if num % 2 == 0:
    print("this num is")
    print("this num is")
print("this num is")
print("even")

id_card = str(input("id_card: "))
if id_card == "present":
    print("Allow student")
else: 
    print("Bunk")
    

marks = int(input("Enter Marks: "))
if marks>90:
    print("Grade A")
elif marks>80:
    print("Grade B")
elif marks>50:
    print("Grade C")
else:
    print("fail")