s=input("enter string")
print("before string-",s)
rev=""
for i in s:
    rev=i+rev
print("after reverse",rev) 
#string is palindrome
if(rev==s):
    print("string is palindrome") 
else:
    print("not palindrome")





