#print sum of given series 1/1+1/2+.............1/n
n=int(input("enter the number of terms: "))
sum=0
i=1
while(i<=n):
    sum=sum+1/i
    i=i+1   
print("sum of series is: ",sum)