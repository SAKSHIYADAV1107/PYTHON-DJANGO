#listwithin a list (nested lists)
a=[[10,20,30],[40,50,60],[70,80,90]]
print(a)
print(a[0][0])
a[0][0]=100
print(a)
print(a[2][0])
a.clear()