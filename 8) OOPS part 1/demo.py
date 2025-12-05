

# # Eg 1 - 

# class Student:
#     name = "Tushar kakad"

# s1 = Student()
# print(s1.name)



# # Eg 2 - 

# class Car:
#     colcor = "blue"
#     brand = "Buggati"
#     engine = "V12"
                                                                                  
# car1 = Car()
# print(car1.colcor)
# print(car1.brand)
# print(car1.engine)






# # [*] __init__() function { Constructors } ->



# Eg 1 -

# class Student:
#     def __init__(self):
#         print(self)
#         print("adding new student in database ..")

# s1 = Student()
# print(s1)



# # Eg 2 - 

# class Student:

#     # # Default constructor 
#     # def __inti__(self):
#     #     pass

#     # Parameterized constructor
#     def __init__(self, name, marks):           # it is compulsory to write self as it is a refrence to 
#                                                # the current instance of the class
#         self.name = name
#         self.marks = marks 
#         print("adding new student in database ..")

# s1 = Student("Karan", 97)
# print(s1.name, s1.marks)

# s2 = Student("arjun", 88)
# print(s2.name, s2.marks)



         


# # [*] Class & Instace Attributes ->



# # Eg 1 - 


# class Student:

#     college_name = "ABC college"  # class attribute  # Attribute that is same for all the students(objects)

#     name = "anonymous"  # object attribute  ( Note ->  obj attr > class attr)

#     def __init__(self, name, marks):           # it is compulsory to write self as it is a refrence to 
#                                                   # the current instance of the class
#         self.name = name    # object attribute
#         self.marks = marks 
#         print("adding new student in database ..")

# s1 = Student("Karan", 97)
# print(s1.name, s1.marks)

# s2 = Student("arjun", 88)
# print(s2.name, s2.marks)

# print(s1.college_name)
# print(Student.college_name)   # printing class attribute 






# # [*] Methods in OOPS  ->



# # Eg 1 - 

# class Student:
#     college_name = "ABC college"

#     def __init__(self,name,marks):
#         self.name = name 
#         self.marks = marks 

#     def welcome(self):
#         print("welcome student", self.name)

#     def get_marks(self):
#         return self.marks 

# s1 = Student("karan", 97)
# s1.welcome()
# print(s1.get_marks())





# # Practice Question - 


# # Que 1 - Create student class that takes name & marks of 3 objects as arguments in constructor.
# #         Then create a method to print the average.


# class Student:

#     def __init__(self,name,marks):
#         self.name = name 
#         self.marks = marks 

#     def get_avg(self):
#         sum = 0 
#         for val in self.marks:
#             sum += val
#         print("Hi", self.name, "Your average score is : ",sum/3)


# s1 = Student("Tony stark", [99,98,97])
# s1.get_avg()

# s1.name = "Ironman"      # You can directly change your attribute value here 
# s1.get_avg()







# # [*] Static Methods 



# # Eg - 

# class Student:

#     def __init__(self,name,marks):
#         self.name = name 
#         self.marks = marks 

#     @staticmethod     # static method that don't use self parameter, it works at class level 
#     def hello():
#         print("Hello")

#     def get_avg(self):
#         sum = 0 
#         for val in self.marks:
#             sum += val
#         print("Hi", self.name, "Your average score is :" ,sum/3)


# s1 = Student("Tony stark", [99,98,97])
# s1.get_avg()

# s1.name = "Ironman"      # You can directly change your attribute value here 
# s1.get_avg()
# s1.hello()







# # [*] Abstraction 


# # Eg - 

# class Car:
    
#     def __init__(self):
#         self.acc = False
#         self.brk = False
#         self.clutch = False 

#     def start(self):
#         self.clutch = True
#         self.acc = True 
#         print("Car started...")

# car1 = Car()
# car1.start()







# # Practice Question 



# # Que 1 -> Create Account class with 2 attributes - balance and account no.
# #          Create methods for debit, credit & printing the balance.



# class Account:
#     def __init__(self, bal, acc):
#         self.balance = bal
#         self.account_no = acc

#     # debit method 
#     def debit(self, amount):
#         self.balance -= amount
#         print("Rs:", amount, "was deducted")
#         print("Total balance = ", self.get_balance())
        
#     # credit method 
#     def credit(self, amount):
#         self.balance += amount
#         print("Rs:", amount, "is credited")
#         print("Total balance = ", self.get_balance())

#     def get_balance(self):
#         return self.balance

# acc1 = Account(10000, 12345)
# print(acc1.balance)
# print(acc1.account_no)
# acc1.debit(1000)
# acc1.credit(500)
# acc1.get_balance()


