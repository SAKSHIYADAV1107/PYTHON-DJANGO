#prg for student marks using console application.
students=[]

while True:
    print("1 for add student record")
    print("2 for display all record")
    print("3 for search")
    print("0 for exit")
    ch=int(input("enter your choice"))
    if(ch==1):
        name=input("enter student name")
        marks=[]
        for i in range(3):
            m=int(input("enter marks"))
            marks.append(m)
        total=sum(marks)
        per=total/3
        #division
        if(per>=60):
            div="I div."
        elif(per>=45 and per<60):
            div="II div"    
        #empty dictionary
        student={"name":name,
                 "marks":marks,
                 "total":total,
                 "per":per,
                 "division":div
                 }
        #append dictionary data into list
        students.append(student)
        print("student record added")
    elif(ch==2):
        if(len(student)==0):
            print("record not found")
        else:
            for x in students:
                print(x["name"])    
                print(x["marks"])
                print(x["per"])
    elif(ch==3):
        search=input("enter record to be search")
        found=False
        for s in students:
            print(s["name"])
            found=True
            break
        if (found==False):
            print("Record not found")
    elif(ch==0):
        break
    else:
        print("Invalid choice")
