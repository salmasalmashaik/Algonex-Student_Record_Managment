file_name= "algonex.txt"
def add_student():
    name=input("enter the student name:")
    roll=int(input("enter the roll:"))
    Branch=input("enter the Branch name:")
    subjects=input("enter the subject name:")
    with open(file_name,"a")as file:
        file.write(f"{name},{roll},{Branch},{subjects}\n")
    print("student record added sucessfully")


def view_student():
    print("\n ...........student record..........")
    try:
        with open(file_name,"r")as file:
            for line in file:
                print(line)
    except FileNotFoundError:
        print("check the file name")

while True:
    print("1.add_student")
    print("2.view_student")
    print("3.exist")
    choice=int(input("enter the choice:"))
    if choice==1:
        add_student()
    elif choice==2:
        view_student()
    elif choice==3:
        print("Exit ")
        break
    else:
        print("invalid input,please enter 1,2,3\n") 

