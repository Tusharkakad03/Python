

# ##  1) Variable in Python  ## 


# name = "Tushar"
# age = 21 
# price = 21.99

# print(name , age , price) 
# print("my name is :",name)

# age2 = age 
# print(age2), 

# print(type(name))
# print(type(age))
# print(type(price))




# ## 2) Data Types in python ## 


# age = 21 
# old = False 
# a = None 

# print(type(age))
# print(type(old))
# print(type(a))




## 3) Comments in python ## 


# Single ine comment 


# multi-line comment 

""" This is comment 
    Python will ignore this 
    Used fro better understanding """





# # # 4) Input in python 


# #  A) Normal input

# # input("Enter your Name :")


# # # a) Sring input 

# name = input("Enter your name :")   # after run you have to pass the value in terminal
# # print("Welcome",name)


# # # b) int input 

# age = int(input("age:"))
# # print(age)


# # c) float input 

# price = float(input("price:"))
# #print(price)

# print("my name is:",name,"And i am",age,"years old")






# # 4) Operators in python 


# # a) Arithmetic Operators 

# a=5
# b=2

# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a%b)    # Remainder
# print(a**b)   # a^b



# # b) Relational Operatord 

# a=50
# b=20

# print(a==b)  #False
# print(a!=b)  #True 
# print(a>b)   #True
# print(a>=b)  #True
# print(a<b)   #False
# print(a<=b)  #False



# # c) Assignment Operator 

# num=10
# num = num + 10  # 10+10 = 20
# # OR 
# num += 10

# num -= 10
# num *= 10
# num /= 10
# num %= 10
# num **= 5 

# print(num)



# # d) Logical Operator

# print(not False)  # True
# print(not True)   # False

# a=50
# b=30
# print(not (a>b))

# val1=True
# val2=False
# print(val1 and val2)
# print(val1 or val2)







# ## 5) Type Casting ## 


# # int to others 

# a = 10 

# print(float(a))
# print(bool(a))
# print(str(a))
# print(complex(a))


# # float to others 

# a = 69.69 

# print(int(a))
# print(bool(a))
# print(str(a))
# print(complex(a))


# # str to others 

# a = "10"

# print(int(a))
# print(bool(a))
# print(float(a))
# print(complex(a))


# # bool to others 

# a = 10.763487969832 

# print(float(a))
# print(int(a))
# print(str(a))
# print(complex(a))


# # complex to others   -> this is not possible , it give error if you try to do it .

# a = 10+0j 

# print(float(a))
# print(bool(a))
# print(str(a))
# print(int(a))






### 6) Conditional statements 



# light = input("light :")

# if(light == "red"):
#     print("Stop")
# elif(light == "Yellow"):
#     print("Look")
# elif(light == "Green"):
#     print("Go")
# else:
#     print("Light is broken")




# # a) Ternary operator 

# food = input("food :")
# eat = "Yes" if food=="cake"   else "no"
# print(eat)

# food = input("food :")
# print("sweet") if food=="cake" or food=="jalebi"  else print("No sweet")




# # b) Cleaver if 

# age = int(input("Enter age : "))
# vote = ("Yes", "No") [age >= 18]
# print(vote)


# sal = float(input("salary : "))
# tax = sal*(0.1, 0.2) [sal <= 50000]
# print(tax)








### Practice Questions ###



# # Que 1 ->  Input 2 numbers and add them 


# num1 = int(input("Enter 1st number : ") )
# num2 = int(input("Enter 2nd number : "))

# print("Sum is :",num1+num2)




# # Que 2 -> Wap a input side of square and print its area 


# side = int(input("Enter a value of side : "))

# print("Area of square is :",side*side)




# # Que 3 -> Wap to input 2 floating point numbers and print their average 


# num1 = float(input("Enter 1st number : "))
# num2 = float(input("Enter 2nd number : "))

# print("Average :",(num1+num2)/2)




## Que 4 -> Wap 2 input numbers a and b , Print True if a is greater than or equal to b. 
##          If not print False 


# num1 = int(input("Enter 1st number : "))
# num2 = int(input("Enter 2nd number : "))

# print(num1>=num2)

# if(num1>=num2):
#     print("True")
# else:
#     print("False")

