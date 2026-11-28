#wap to reverse any digit integer no.using function
import re


def reverse():
  n=int(input("enter any number"))
  print(n)
while(n!=0):
    a=n%10
    res=(res*10)+a
    n=n//10
reverse()

