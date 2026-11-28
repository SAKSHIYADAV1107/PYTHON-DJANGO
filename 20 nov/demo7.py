try:
 x=int(input("enter a number"))
 y=int(input("enter another number"))
 z=x/y
except ZeroDivisionError:
 print("no must be >zero")
else:
 print(z)
finally:
 print("executed") 
