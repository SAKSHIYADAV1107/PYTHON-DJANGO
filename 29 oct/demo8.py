#armstrong no.
n=int(input("enter any number"))
res=0
temp=n
while(n!=0):
    a=n%10
    res=res+(a**3)
    n=n//10
if(res==temp):
    print("no isarmstrong")
else:
    print("no is not armstrong")

    
    #practice no.
    #371
    #9474
