#print even and odd numbers
n=int(input("enter limit"))
for i in range(1,n+1):
    if(i%2==0):
        print(i,"is even number")
    else:
        print(i,"is odd number")