Student = {}
while True:
    print("\n------STUDENT RESULT MANGER-----")
    print("1.Add student")
    print("2.View student")
    print("3.Check result")
    print("4.Exit")

    choice = input("Enter your choice = ")

    if(choice == "1"):
        name = input("enter the name of student = ")
        marks = int(input("enter the marks of student = "))
        Student[name] = marks
        print(f"{name} is Sucessfully added")

    elif(choice == "2"):
        if  not Student:
            print("There is no student")
        else:
            for name , marks in Student.items():
             print(f"{name} : {marks}")

    elif(choice == "3"):
        name = input("enter the name of student = ")
        if name in Student:
            marks = Student[name]

            if(marks>=40):
              print("Pass")

        else:
            print("Fail")

    elif(choice == "4"):
        print("Exiting....")
        break

    else:
     print("Invalid Statment")


