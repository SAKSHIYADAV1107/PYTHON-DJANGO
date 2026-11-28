#private variable double underscore
#protected variable single underscore
class number:
    def f1(self):
        self.__x=10  #private variable
        self._y=20   #protected variable
        print(self.__x)
        print(self._y)
obj=number()
obj.f1()
print(obj._y)  #protected variable can be accessed outside the class        