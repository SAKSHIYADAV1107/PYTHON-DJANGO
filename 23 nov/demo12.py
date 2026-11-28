# class product:
#     def setdata(self):   
#         self.qty=5
#         self.price=1000
#     def display(self):
#         print(self.qty*self.price)    
# object=product() 
# object.setdata() 
# object.display()

# class product:
#     def setdata(self,x,y):   
#         self.qty=x
#         self.price=y
#     def display(self):
#         print(self.qty*self.price)    
# object1=product() 
# object1.setdata(3,5000) 
# object1.display()

# object2=product() 
# object2.setdata(5,5800) 
# object2.display()

# object3=product() 
# object3.setdata(2,6000) 
# object3.display()

class product:
    def setdata(self,x,y):   
        self.qty=x
        self.price=y
    def display(self):
        return(self.qty*self.price)    
object1=product() 
object1.setdata(3,5000) 
print(object1.display())

object2=product() 
object2.setdata(5,5800) 
print(object2.display())

object3=product() 
object3.setdata(2,6000) 
print(object3.display())
