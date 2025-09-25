
#problems
def program1():
    with open("students.txt", "w") as file:
        for i in range(5):
            name = input(f"Enter name of student {i+1}: ")
            file.write(name + "\n")
    print("Student names written to students.txt")

def program2():
    filename = "students.txt"
    if os.path.exists(filename):
        with open(filename, "r") as file:
            print("File contents:")
            print(file.read())
    else:
        print(f"The file '{filename}' does not exist.")

def program3():
    with open("student.txt", "w") as file:
        file.write("Your Name Here")   # Replace with your real name
    print("student.txt created and your name has been written inside it.")

# Menu
while True:
    print("\nChoose an option:")
    print("1. Write 5 student names into students.txt")
    print("2. Check if students.txt exists and read it")
    print("3. Create student.txt and write your name into it")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        program1()
    elif choice == "2":
        program2()
    elif choice == "3":
        program3()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice, please try again.")


