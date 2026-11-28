#file not found error
try:
 fp=open("student.txt","r")
 s=fp.read()
 print(s)
except FileNotFoundError:
 print("file not found")
else:
 print("file content-",s)