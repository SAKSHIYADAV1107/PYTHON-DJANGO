print("press 1 for km to meter")
print("press 2 for meter to km")
print("press 3 for farenheit to celcius")
print("press 4 for celcius to farenheit")
print("press 5 for kilogram to gram")
print("press 6 for gram to kilogram")
ch=int(input("enter your choice"))
value=float(input("enter value0"))
if(ch==1):
    result=value/1000
    print("result-",result)
elif(ch==2):
    result=value*1000
    print("result-",result)
elif(ch==3):
    result=(value*9/5)+32
    print("result-",result)
elif(ch==4):
    result=(value-32)*5/9
    print("result-",result)
elif(ch==5):
    result=value*1000
    print("result-",result)
elif(ch==6):
    result=value/1000
    print("result-",result)
