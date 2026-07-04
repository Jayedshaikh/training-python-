# class Student:
#     #data member
#     rollno = 101

#     def msg(self): #member fun
#         print("hello world")

# obj = Student()
# print(obj.rollno)
# obj.msg()
# print(obj)


# =================================
# class Demo:
#     def __init__(self):
#         print(" i am consttuctor and i always called first")
#     #instance mehtod
#     def info(self):
#         print("one obj")
# obj = Demo()
# obj.info()

# ===========================================
# class Hod:
#     def __init__(self):#constructor
#         self.name='jayed'
#         self.age=21
#         self.id=1224
#     def info(self):#instance method
#         print("naem :", self.name)
#         print("age :", self.age)
#         print("id :", self.id)
# obj = Hod()# object creation
# obj.info()

#parameterized const ================================
# class Hod:
#     def __init__(self, name,age,id):#constructor
#         self.name=name
#         self.age=age
#         self.id=id
#     def info(self):#instance method
#         print("naem :", self.name)
#         print("age :", self.age)
#         print("id :", self.id)
# obj = Hod('jayed',21,122024) #object creation
# obj.info()

# instance variablr always depends on state of object >> example give below >>=======================

# class New:
#     def __init__(self):
#         self.a=10

# obj1= New()
# obj2= New()
# obj3= New()
# obj1.a=20
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)


# static variable delete modify update using class name ==========================

# class New:
#     a=10
#     def __init__(self):
#         self.name='jayed'

# obj1= New()
# obj2= New()
# obj3= New()
# New.a=50
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)

# ===============================
# class College:
#     collagename='sitrc'
#     def __init__(self):
#         self.studentname='prashant'
# principal = College()
# teacher = College()
# student = College()

# print("principal:",principal.collagename,"...",principal.studentname)
# print("teacher:",teacher.collagename,"...",teacher.studentname)
# print("student:",student.collagename,"...",student.studentname)
# College.collagename='hbd'
# principal.studentname='jayed shaikh'
# print("principal:",principal.collagename,"...",principal.studentname)
# print("teacher:",teacher.collagename,"...",teacher.studentname)
# print("student:",student.collagename,"...",student.studentname)

#accesig and delete instance variable from the class=========================
# class Student:
#     def __init__(self):
#         self.s_name= input("enter name :")
#         self.s_rollno =101
    
#     def getdata(self):
#         self.s_mb= 7366372829  #instance variable

# obj = Student()
# obj.getdata()
# obj.s_branch ='CS'
# del obj.s_rollno
# print(obj.__dict__)

# class declaaration method 
# >> instance method (instance always use self as parameter)
# >> static method 
# >> class method


# static method example=========================================================
# class Student:
#     @staticmethod
#     def get_personal_details(f_name,l_name):
#         print("your personal detials:",f_name,l_name)

#     @staticmethod
#     def contact_details(mob_no, rollno):
#         print("your personal detials:",mob_no,rollno)

# Student.get_personal_details("jayed","shaikh")
# Student.contact_details(192233223,202)


# ===========================================
# inheritance 3 types >>>>>>>> single, multipe, multilevel

#>>example multilevel and single inheritance
# class Inheritance:
#     def collegename(self):
#         print("sitrc")
    
# class Inherited(Inheritance):
#     def stud_info(self):
#         print("naem: jayed shaikh")
#         print("branch : cs")


# class baseclass(Inherited):
#     def basmethod(self):
#         print("i am base class")

# obj = baseclass()
# obj.collegename()
# obj.stud_info()
# obj.basmethod()

# Example multiple inheritnace =============================================

# class SubMarks:
#     math=int(input("enter math marks :"))
#     c=int(input("enter math marks :"))
#     DE=int(input("enter math marks :"))

# class PracMarks:
#     pract=int(input("enter practical marks :"))

# class Result(SubMarks,PracMarks):
#     def total(self):
#         if self.math>=40 and self.c>=40 and sel455f.DE>=40 and self.pract>=20:
#             print("pass....")
#         else:
#             print("fail!!")

# obj = Result()
# obj.total()


# class Add1:
#     a =3
#     b=2
#     def add(self):
#         print(self.a+self.b)

# class Add2:
#     p =10
#     q =5
#     def add(self):
#         print(self.p+self.q)

# class Base(Add1,Add2):
#     print("reault :")

# obj = Base()
# obj.add()

# ====================================================
#abstraction>>>>
# ABC model use for abstraction (abstract base class) , abstract method

# from abc import ABC, abstractmethod

# from abc import ABC, abstractmethod 
# class Help4code(ABC):
#     @abstractmethod
#     def trainning(self):
#         pass
 
#     @abstractmethod
#     def placement(self):
#         pass

# class Ashish(Help4code):
#     def trainning(self):
#         print("c,cpp,py")
    
#     def placement(self):
#         print("java placement")

# class Sayali(Help4code):
#     def trainning(self):
#         print("java, advjava")
    
#     def placement(self):
#         print("senior developer")

# class Jayed(Help4code):
#     def trainning(self):
#         print("python")
    
#     def placement(self):
#         print("AI engineer")


# obj = Ashish()
# obj.trainning()
# obj.placement()

# obj = Sayali()
# obj.trainning()
# obj.placement()

# obj = Jayed()
# obj.trainning()
# obj.placement()

# banking system>> abstraction


# from abc import ABC, abstractmethod
# class Irctc(ABC):

#     @abstractmethod
#     def bookTicket(self):
#         pass

# class MakeMyTrip(Irctc):
#     def bookTicket(self):
#         print(" ==================== ")
#         print("   welcome toj makemytrip.com")
#     self.source= input("enter source station name:")
#     self.destination = input("enter destination name")
#     self.date = input("enter date")

# class GOIbibo(Irctc):
#     def bookTicket(self):
#         print(" ==================== ")
#         print("   welcome toj goibibo.com")
#     self.source= input("enter source station name:")
#     self.destination = input("enter destination name")
#     self.date = input("enter date")

# class Yatra(Irctc):
#     def bookTicket(self):
#         print(" ==================== ")
#         print("   welcome toj yatra.com")
#     self.source= input("enter source station name:")
#     self.destination = input("enter destination name")
#     self.date = input("enter date")


# m = MakeMyTrip()
# m.bookTicket()
# g = GOIbibo()
# g.bookTicket()
# y = Yatra()
# y.bookTicket()


# imp >>>>>>>
# python does not support the method overloading and constructor ovetloading 

# ==================================
# example for mehtod overloading not support >>>
# class Arithmatic():
#     def add(self,a):
#         print(a)
#     def add(self,a,b):
#         print(a+b)
#     def add(self,a,b,c):
#         print(a+b+c)

# obj = Arithmatic()
# obj.add(10)
# obj.add(5,7)
# obj.add(3,6,1)

#smae problem in constructor overloading also
# class Arithmatic:
#     def __init__(self):
#         print("there is no argument")
#     def __init__(self,a):
#         print("there is one argument")
#     def __init__(self,a,b):
#         print("there is two argument")

# obj = Arithmatic()
# obj = Arithmatic(5)
# obj = Arithmatic(3,5)

# ================================================
# method overriding

# class Rbi:
#     def homeloan(self):
#         print("rate of intrest home rbi 8%")

#     def carloan(self):
#         print("rate of intrest car rbi 7%")

# class Sbi(Rbi):
#     def homeloan(self):
#         print("rate of intrest home sbi 10.5%")
#         super().homeloan()
# obj = Sbi()
# obj.homeloan()
# obj.carloan()


# constructor overriding example

# class Father:
#     def __init__(self):
#         print("father : i am in time at breakfast table")
# class child(Father):
#     def __init__(self):
#         print("child : i will be late for breakfast")

# obj = child()

# ===================================================================================
# Encapsulation>>>

# class Base:
#     def __init__(self):
#         print("parent class constructor called")
#         self.a='parent'
#         self.__c='ashish'
    
# class Derived(Base):
#     def __init__(self):
#         Base.__init__(self)
#         # print("calling private memeber of  base calss: ")
#         # print(self.a)
#         # print(self.__c)

# # obj1 = Derived()
# # print(obj1.a)
# # print(obj1.__c)
# obj2 = Base()
# print(obj2.a)
# print(obj2.__c)

# same example for rrotected>>>>>

# class Base:
#     def __init__(self):
#         print("parent class constructor called")
#         self.a='parent'
#         self._c='ashish'
    
# class Derived(Base):
#     def __init__(self):
#         Base.__init__(self)
#         print("calling private memeber of  base calss: ")
#         print(self.a)
#         print(self._c)

# obj1 = Derived()
# print(obj1.a)
# print(obj1._c)
# obj2 = Base()
# print(obj2.a)
# print(obj2._c)


# class Rbi:
#     def publicPolicy(self):
#         print("check the public policy of fbi")
    
#     def __privatePolicy(self):
#         print("therre is some private policy ehcih is not accessible for public")
    
# class Sbi(Rbi):
#     def __init__(self):
#         Rbi.__init__(self)

#     def callingPublicMathod(slef):
#         print("\nInside child class")
#         self.publicPolicy()
    
#     def callinPrivateMethod(self):
#         self.__privatePolicy()

# obj1 = Sbi()
# obj1.callingPublicMathod()
# obj1.callinPrivateMethod()
# obj1.publicPolicy()
# obj1.__privatePolicy()
# obj2 = Rbi()
# obj1.callingPublicMathod()
# obj1.callinPrivateMethod()
# obj1.publicPolicy()
# obj1.__privatePolicy()

# <<<<destructor use to reallocated the resourcess occupied by objects >>>>

#************************************************************************************
# name = "jayed"

# if name == "teacher" or name=="admin":
#     print("correct")
# else:
#     print("incorrect")
