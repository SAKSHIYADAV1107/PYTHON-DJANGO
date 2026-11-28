class product:
    #parameterized constructor
    def __init__(self,x,y):   
        self.qty=x
        self.price=y
    def show(self):
        print(self.qty*self.price)
    #destructor
    def __del__(self):
        print("object destroyed")    
object1=product(3,5000)
object1.show()

object2=product(2,5800)
object2.show()

object3=product(2,6000)
object3.show()