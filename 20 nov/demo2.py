import os
if os.path.exists("student.txt"):
#  os.remove("students.txt")
 fp=open("student.txt","r")
 s=fp.read()
 print(s)
#  fp.close()
else:
 print("file not found")
