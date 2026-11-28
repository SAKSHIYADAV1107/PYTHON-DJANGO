#fromkeys();- this method removes duplicate data from the list and returns a dictionary with unique values as keys and None as values.
a=[1,2,3,4,5,6,7,8,9,10,1,2,3,4,5]
print(a)
x=list(dict.fromkeys(a))
print(x)
