


# # [*] del keyword 



# # Eg - 

# class Student:
#     def __init__(self,name):
#         self.name = name 

# s1 = Student("Tushar")
# print(s1.name)     # it will print the name normally

# del s1.name
# print(s1.name)    # it will give error as we deleted the object properties value







# # [*] Private(like) attributes & methods



# # Eg 1 - 


# class Account:
#     def __init__(self, acc_no, acc_pass):
#         self.acc_no = acc_no 
#         self.__acc_pass = acc_pass        # __acc__pass is now private variable hence will not be 
#                                           # accessible outside the class and gives error 

#     def reset_pass(self):
#         print(self.__acc_pass)       # It will not give error as it is inside the class
    
# acc1 = Account("12345", "abcde")
# print(acc1.acc_no)
# # print(acc1.__acc_pass)    # it will give error as it is triying to print private variable 
# print(acc1.reset_pass())    # It will not give any error as it is inside the class 



# # Eg 2 - 


# class Person:
#     __name = "Anonymous"     # private variable 

#     def __hello():             # private method 
#         print("Hello Person")        

# p1 = Person()

# print(p1.__name)    # Error as the variable id private 
# print(p1.__hello())   # Error as the method is private 
 



# # Eg 3 - 


# class Person:
#     __name = "Anonymous"     # private variable 

#     def __hello(self):             # private method 
#         print("Hello Person")

#     def welcome(self):
#         self.__hello()
        

# p1 = Person()

# print(p1.welcome())   # Now it will print the content of private function as 
#                       # it is getting call from normal function








# # [*] Inheritance 



# # Eg - 


# class Car:
    
#     color = "black"

#     @staticmethod
#     def start():
#         print("Car started ...")
    
#     @staticmethod
#     def stop():
#         print("Car stopped ..")

# class ToyotaCar (Car):

#     def __init__(self, name):
#         self.name = name 

# car1 = ToyotaCar("Fortuner")
# car2 = ToyotaCar("Bugatti")

# print(car1.start())
# print(car1.name)
# print(car1.color)





# # Multilevel Inheritance 


# class Car:
#     @staticmethod
#     def start():
#         print("Car started...")
    
#     @staticmethod
#     def stop():
#         print("car stopped !!!")

# class ToyotaCar(Car):
#     def __init__(self, brand):
#         self.brand = brand

# class Fortuner(ToyotaCar):
#     def __init__(self, type):
#         self.type = type

# car1 = Fortuner("diesel")
# car1.start()     # The start() method is not in Fortuner class, but stll dune to mutliple inheritance 
#                  # it will run the method and print the output.





# # Multiple Inheritance 


# class A:
#     varA = "Welcome to class A"

# class B:
#     varB = "Welcome to class B"

# class C(A,B):
#     varC = "Welcome to class C"

# c1 = C()
# print(c1.varC)
# print(c1.varB)
# print(c1.varA)








# # [*] super method 


# # Eg - 

# class Car:
#     def __init__(self, type):
#         self.type = type

#     @staticmethod
#     def start():
#         print('car is started...')
    
#     @staticmethod
#     def stop():
#         print("car is stopped !!")
    
# class ToyotaCar(Car):
#     def __init__(self, name, type):
#         super().__init__(type)       # super() method will access the constructor(type variable) of parent
#                                      # class (Car) instead of child class (ToyotaCar)
#         self.name = name
#         super().start()          # super method also used to access the method of parent class\



# car1 = ToyotaCar("prius", "Petrol")
# print(car1.name)
# print(car1.type)






# # [*] class method 


# # Eg - 

# class Person:
#     name = "anonymous"

#     def changeName(self, name):
#         # self.name = name
#          Person.name = name    # 3) Now it will give you the same value in both the print statement
#         # self.__class__.name = "Rahul"     # Another way to write it for class method 

# p1 = Person()
# p1.changeName("rahul kumar")   # 1) Here it will chnage the name to rahul kumar
# print(p1.name)
# print(Person.name)   # 2) But if you print this the name is still the same, because the changename method 
#                      # created seperate name attribute in p1 object.




# # class method - using @classmethod ( # decorator)


# class Person:
#     name = "anonymous"

#     @classmethod
#     def changeName(cls, name):
#         cls.name = name 

# p1 = Person()
# p1.changeName("rahul kumar")
# print(p1.name)
# print(Person.name)






# # [*] Property decorator - @property 


# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math
#         self.percentage = str((self.phy + self.chem + self.math) / 3) + "%"


# stu1 = Student(98,97,99)
# print(stu1.percentage)

# # Now we wannt to change student physics marks and calculated average

# stu1.phy = 86
# print(stu1.phy)
# print(stu1.percentage)   # It will change the physics marks but the percentage will remain the same




# # We can solve able problem as below - 


# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math
        
#     def calcPercentage(self):
#         self.percentage = str((self.phy + self.chem + self.math) / 3) + "%"

# stu1 = Student(98,97,99)

# stu1.phy = 86
# print(stu1.phy)
# stu1.calcPercentage()
# print(stu1.percentage)  





# # We can also do this using @property decorator 


# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math
        
#     @property
#     def percentage(self):
#         return str ((self.phy + self.chem + self.math) / 3) + "%"

# stu1 = Student(98,97,99)
# print(stu1.percentage)

# stu1.phy = 86
# print(stu1.percentage)  








# # [*] polymorphism : Operator Overloading


# # Eg - Same operator(+) is having different meaning 

# print(1 + 2)   #3
# print(type(1))
# print("Tushar" + "kakad")    # concatenate
# print(type("Tushar"))
# print([1,2,3] + [4,5,6])     # merge

# # This all above is implicit overloading, done by pythyon itself





# # Eg - Operator overloading - (+) sign to do complex addition - explicit way to do overloading 


# class Complex:
#     def __init__(self, real, img):
#         self.real = real
#         self.img = img

#     def showNumber(self):
#         print(self.real,"i +", self.img,"j")
    
#     # def add(self, num2):
#     #     newReal = self.real + num2.real 
#     #     newImg = self.img + num2.img
#     #     return Complex(newReal, newImg)

#     #using dunder dunction
#     def __add__(self, num2):
#         newReal = self.real + num2.real 
#         newImg = self.img + num2.img
#         return Complex(newReal, newImg)
    
#     def __sub__(self, num2):
#         newReal = self.real - num2.real 
#         newImg = self.img - num2.img
#         return Complex(newReal, newImg)

# num1 = Complex(1, 3)
# num1.showNumber()

# num2 = Complex(4, 7)
# num2.showNumber()

# # num3 = num1.add(num2)
# # num3.showNumber()

# #using  Dunder function - simple way to do it 
# num3 = num1 + num2 
# num3.showNumber() 









# # Practice Questions - 



# # Que 1 -> Define a Cricle class to create a cricle with radius r using the condtructor.
# #          Define an Area() method of the class which calculates the area of the circle.
# #          Define a Perimeter() method of the class which allows you to calculate the perimeter of the circle.


# class Circle:
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return (22/7) * self.radius ** 2
    
#     def perimeter(self):
#         return 2 * (22/7) * self.radius
    
# c1 = Circle(21)
# print(c1.area())
# print(c1.perimeter())





# # Que 2 -> Define a Employee class with attributes role, department & salary. This class
# #          showDetails() method.
# #          Create an Engineer class that inherits properties from Employee & 
# #          attributes : name & age.


# class Employee:
#     def __init__(self, role, dept, salary):
#         self.role = role
#         self.dept = dept 
#         self.salary = salary

#     def showDetails(self):
#         print("role =", self.role)
#         print("dept =", self.dept)
#         print("salary =", self.salary)

# class Engineer(Employee):
#     def __init__(self, name, age):
#         self.name = name 
#         self.age = age 
#         super().__init__("Engineer", "IT", "75,000")

# engg1 = Engineer("Elon musk", 40)
# engg1.showDetails()





# # Que 3 -> Create a class caleed Order which stores item & its price.
# #          Use Dunder function __gt__() to convey that.
# #          order1 > order2 if price of order1 > price of order2


# class Order:
#     def __init__(self, item, price):
#         self.item = item
#         self.price = price

#     def __gt__(self, odr2):
#         return self.price > ord2.price

# ord1 = Order("chips", 20)
# ord2 = Order("tea", 15)

# print(ord1 > ord2)   # True




