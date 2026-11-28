#tuple:- it is collection of same or different data types,it is immutable,it is also a constructor,it is same as list but in terms of ordered indexind and allows duplicate values.
a=(10,20,30,40,50)
print(type(a))
print(a)
#number functions
print("length:", len(a))
print("maximum:", max(a))
print("minimum:", min(a))
print("sum:", sum(a))
#convert tuple into list
b=list(a)
print("converted list:", b)
b.append(60)
print("after adding new element:", b)
#convert list into tuple
c=tuple(b)
print("converted tuple:", c)
