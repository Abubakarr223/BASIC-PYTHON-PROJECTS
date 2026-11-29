student = {}

while True:
    print("1. Add Student")
    print("2. View Student")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # 1. <== Add student
    if choice == "1":
        name = str(input("Enter student name: "))
        marks = int(input("Enter student marks: "))
        print(f"{name} successfully added")
        student[name] = marks

    # 2. <== View student
    elif choice == "2":
        if not student:
            print("Student not found")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

    # 3. <== Check Result
    elif choice == "3":
        name = input("Enter name of the student: ")

        if name in student:
            marks = student[name]

            if marks >= 40:
                print("Pass: ", marks)
            else:
                print("Fail: ", marks)

    # 4. EXIT
    elif choice == "4":
        print("Exiting!!")
        break
    else:
        print("Invalid choice")

# Not fully made, just for practice
