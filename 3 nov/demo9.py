#unpacking in tuple
name=("john","ram","ravi")
print(name)
#(x,y,*z)=name
#(x,y,z)=name
(*x,y,z)=name
print(x)
print(y)
print(z)