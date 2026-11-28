#prg for diff. arithmatic operations.
print("1 for addition")
print("2 for subtraction")
print("3 for multiplication")
print("4 for division")
choice = int(input("Enter your choice: "))
a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))

if(choice==1):
    c=a+b
    print("Sum=",c)
elif(choice==2):
    c=a-b
    print("Difference=",c)
elif(choice==3):
    c=a*b
    print("Product=",c)
elif(choice==4):
    c=a/b
    print("Quotient=",c)