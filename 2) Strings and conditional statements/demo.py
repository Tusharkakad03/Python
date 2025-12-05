

### [1] Strings in Python ### 



# # 1) Basic Structure 


# str1 = "This is a String , It's enclosed in double quote"
# str2 = 'Tushar Kakad'  # here problem is that apostropi symbol consider as single qoute , 
#                         #hence double  quote is used
# str3 = """Cyber Security
#            is used to maintain 
#            confidentilaity , integrity and value of
#            users data."""   # To write mulitple lines on differnt lines we used triple quote

# print(str1)
# print(str2)
# print(str3)





# # 2) Basic Operations 


# # a) Concatenation

# str1 = "Hello"
# str2 = "World" 
# print(str1+str2)



# # b) Escape sequence Character (\n -> used to provide next line)

# print("This is a string.\n Written in Python language")




# # c) Length in Str

# str = "Tushar kakad"
# print(len(str))





# # d) Indexing

# str = "Tushar_kakad"
# print(str[0])
# print(str[6])  # it will print underscore , because it also consider spaces, underscore and other special characters

# str[4] = "R" 
# print(str)  # it will give error, because str does not support item assignments 




# # e) Slicing -> Accessing parts of string 


# str = "Tushar_Kakad"

# print(str[0:4])
# print(str[:4])
# print(str[2:8])
# print(str[3:])  # It will print from 3 to end
# print(str[:7])  # It will from 0 to 7   

# # Negative indexing 

# print(str[-6 : -1]) 





# 3) String Functions 



# #  a) endsWith("er") -> return true if string ends with substring

# str = "I am a Coder"
# print(str.endswith("er"))
# print(str.endswith("app"))



# # b) captalize() -> Captalize 1st character

# str = "tushar kakad"
# print(str.capitalize())



# # c) replace(old,new) -> Replace all occurances of old string

# str = " I am learning python from Youtube"
# print(str.replace("o" , "s"))
# print(str.replace("python","javascript"))



# # d) find(word) -> Returns 1st index of 1st occurrer

# str = "I am studying python from apna college"
# print(str.find("from"))
# print(str.find("o"))
# print(str.find("javascript"))    # it will return negative index cause the provided word is not present in string 
# print(str.find('q'))            # it will return negative index cause the provided char is not present in string 




# # e) count("am") -> counts the occurences of substring  -> 
# #                   Means it counts how many particular word occured in a given string 


# str = " I am studying python and javascript and css from youtube " 
# print(str.count("and"))
# print(str.count("a"))





# # practice Question  # #


# # Que 1 ->  Wap to input users first name &  print its length 

# str = input("Enter your first name : ")
# print(len(str))



# # Que 2 -> Wap to find the occurrenence of "$" in a string 

# str = "Tush$r k$aka$d"
# print(str.count("$"))






## [2] Conditional Statements ##




# marks = int(input("Enter marks : "))

# if(marks>90):
#     grade = "A"
# elif(marks<=90 and marks>80):
#     grade = "B"
# elif(marks<=80 and marks>70):
#     grade = "C"
# elif(marks<=70 and marks>60):
#     grade = "D"
# else :
#     grade = "Pass"

# print("Your grade is :",grade)





# # #  1) Nesting # # 



# age = int(input("Enter age : "))

# if(age >=18):
#     if(age >=80):
#         print("Cant drive")
#     else:
#         print("Can drive")
# else:
#     print("Cant drive")





# # Practice Questions # #


# # Que 1 -> WAP to check if a number entered by user is odd or even

# num = int(input("Enter a number : "))

# if(num % 2 == 0):
#     print("EVEN number")
# else:
#     print("ODD number")




# # Que 2 -> WAP to find the greatest of 3 numbers entered by the user 

# a = int(input("Enter first number : "))
# b = int(input("Enter second number : "))
# c = int(input("Enter third number : "))

# if(a>b and a>c):
#     print("A is the greatest number")
# elif(b>a and b>c):
#     print("B is the greatest number")
# else:
#     print("C is the greatest number")




# # Que 3 -> WAP to check if a number is Multiple of 7 or not

# num = int(input("Enter a number : "))
# if(num % 7 == 0):
#     print("Divided by 7")
# else:
#     print("NOT divided by 7")
