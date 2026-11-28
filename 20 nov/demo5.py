a=[10,20,30]
try:
    print(a[3])
except IndexError:
    print("index out of range")
    print(a[2])    