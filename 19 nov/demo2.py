#nested lists
a=[[1,2,3],[4,5,6],[7,8,9]]
print(a)
b=[]
for x in a:
    if x not in b:
        b.append(x)
print("data in list b is")
print(b)