#nested function
#function within function
#nested function
def outer():
    x=10
    def inner():
        print(x)
    inner()    
outer()    