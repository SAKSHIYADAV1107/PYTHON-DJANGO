#hierarchical inheritance:-one base class multiple derived class
class area:
    def seta(self):
        self.a=2.5
        return(self.a)
    def seta(self):
            self.b=4.2
            return(self.b)
class circle(area):    
    def f1(self):
        self.r=area.seta(self)
        print(3.14*self.r*self.r)
class rectangle(area):
     def f2(self):
          self.l=area.seta(self)
          self.b=area.seta(self)
          print(self.l**self.b)

obj=circle()
obj.f1()       
obj1=rectangle()
obj1.f2() 
