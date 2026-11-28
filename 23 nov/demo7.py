#local and global variables
x=10
print("x=",x)
def demo():
    global y
    global x
    y=20
    x+=10
    print("inside fiunction x=",x)
    print("inside function y=",y)

demo()    
print("outside function y=",y)
