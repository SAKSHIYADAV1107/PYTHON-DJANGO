import sys
student=[]
while True:
    print("1. add record")
    print("2. display record")
    print("3. search record")
    print("4. delete record")
    print("5. exit")
    ch=int(input("enter your choice"))
    if(ch==1):
        name=input("enter name")
        rollno=int(input("enter rollno"))
        marks=float(input("enter marks"))
        student.append([name,rollno,marks])
    elif(ch==2):
        print(student)
    elif(ch==3):
        rollno=int(input("enter rollno to search"))
        for i in student:
            if(i[1]==rollno):
                print(i)
                break
        else:
            print("record not found")
    elif(ch==4):
        rollno=int(input("enter rollno to delete"))
        for i in student:
            if(i[1]==rollno):
                student.remove(i)
                print("record deleted")
                break
        else:
            print("record not found")
    elif(ch==5):
        sys.exit()
