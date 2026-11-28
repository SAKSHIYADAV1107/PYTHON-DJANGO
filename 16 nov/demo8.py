a=["test","string"]
print(a)
print("-".join(a))


s="abc"
# s[0]="x" #immutable
# print(s)
list1=list(s)
print(list1)
list1[0]='x'
print(list1)
s1="".join(list1)
print(s1)
#method2 
s2=s.replace("a","x")
print(s2)

s3="text data"
print(s3.find("test")) #0 for found
print(s3.find("xyz"))  #-1 for not found