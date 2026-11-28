x=open("student.txt","w")
a=["name: John","age: 20","grade: A",
   "name: Jane","age: 22","grade: B"
   ]
x.writelines(a)
print("file created successfully")
print("file content-",a)
x.close()