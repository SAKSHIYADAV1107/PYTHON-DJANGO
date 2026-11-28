import sys
student=[]

while True:
    print("1 for add")
    print("2 for display")
    print("0 for exit")
    ch=int(input("enter your choice"))
    if(ch==1):
        name=input("enter your name")
        age=input("enter age")
        marks=input("enter marks")
        x=[name,age,marks]
        student.append(x)
        print("student added")
    elif ch==2:
       if len(student) ==0:
           print("no student record found")
       else:
           print("\n-- student records----")
           for x in student:
                print("name:",x[0])
                print("age:",x[1])
                print("marks:",x[2])
                print("--------------")
    elif(ch==0):
        sys.exit()
    else:
        print("invalid choice")
    
            
    