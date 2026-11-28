per=float(input("Enter percentage: "))
if(per>=60):
    print("Grade A")
elif(per>=45 and per<60):
    print("Grade B")
elif(per>=33 and per<45):
    print("Grade C")
else:
    print("Fail")