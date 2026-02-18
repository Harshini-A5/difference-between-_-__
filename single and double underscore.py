#difference between single and double underscore
'''we generally use it for private variables that means when ever we use double leading underscore for a variable our python interpreter treats it as a special variable to avoid name conflits with methods in inner classes'''
'''class Employee():
    def __init__(self):
        self.name="Harshini"
        self._mailid="Harshini@codegnan.com"
        self.__salary=10000#private variable
a=Employee()
print(dir(a))
print(a.name)
print(a._mailid)
#print(a.__salary)#error-private variable should call as employee
print(a._Employee__salary)'''



'''class Employee1():
    def __init__(self):
        self.name="Harshini"
        self._mailid="Harshini@codegnan.com"
        self.__salary=10000#private variable
class Employee2():
    def __init__(self):
        self.name="Hasini"
        self._mailid="Hasini@codegnan.com"
        self.__salary=10000
class Employee3():
    def __init__(self):
        self.name="padma"
        self._mailid="padma@codegnan.com"
        self.__salary=30000
a=Employee1()
b=Employee2()
c=Employee3()
print(dir(a))
print(dir(b))
print(dir(c))
print(a.name)
print(a._mailid)
#print(a.__salary)#error-private variable should call as employee
print(a._Employee1__salary)
print(b.name)
print(b._mailid)
print(b._Employee2__salary)
print(c.name)
print(c._mailid)
print(c._Employee3__salary)'''


#polymorphism
#operator overloading->an operator performs various types in various datatypes
'''a=2;b=5
print(a+b)
print(a.__add__(b))
print(a.__add__(4))
print(a.__sub__(1))
print(a.__mul__(5))
print(a.__pow__(2))
#print(a.__div__(2))#error as no predefined function div
print(a.__ge__(1))
print(a.__le__(10))
a=[1,2,3,4,5,6];b=[6,7,8,9,10]
print(a.__add__(b))
print(a.__getitem__(3))
print(b.__getitem__(4))
a="code";b="gnan"
print(a.__add__(b))
print("vijaya".__add__("harshini"))
print(a.__add__(" "+b))
print("vijaya".__add__(" "+"harshini"))'''

#operator overriding
'''class A():
    def __init__(self,a):
        self.a=a
        #print(a)
    def __add__(self,val):#add is getting overriding as add is overrided by the * in the class
        return self.a*val.b
class B():
    def __init__(self,b):
        self.b=b
x=A(4)
y=B(6)
print(x+y)#it should be only the + if we use add as fun or - if we use sub'''


