

 # # [*]  FUNCTIONS IN PYTHON  [*]



# # E.g -

# def sum(a,b):
#     s = a+b
#     return s 
# print(sum(2,3))


# def sum(a,b):
#     s = a+b
#     print(s)
#     return s
# sum(2,3) 



# # E.g - 

# #function defination
# def sum(a,b): # parameters
#     return a+b
# add = sum(18,17) # function call; arguments
# print(add)


# def print_hello():
#     print("Hello")

# print_hello()
# print_hello()

# output = print_hello()
# print(output)           # it will give output as none, as this fuction is not rturning aything.



# # E.g - Average of 3 numbers 

# def avg(a,b,c):
#     a = (a+b+c)/3
#     print(a)
# avg(3,4,5)





# # [*] Default parameters


# def cal_prod(a=2, b=1):   # default parameters
#     print(a*b)
#     return a*b
# cal_prod()         # No argument passed





# [*] Practice Questions



# # Que 1 ->  WAF to print the length of a list. (list is the parameter)  
 
# cities = ["Delhi","Pune","mumbai","Nashik","Nagar"]
# heros = ["Ironman","Thor","Superman","Hulk","Krish","Shaktiman"]

# def print_len(list):
#     print(len(list))
# print_len(cities)
# print_len(heros)




# # Que 2 ->  WAF to print the elements of a list in a single line. (list is the parameter)

# cities = ["Delhi","Pune","mumbai","Nashik","Nagar"]
# heros = ["Ironman","Thor","Superman","Hulk","Krish","Shaktiman"]

# def print_len(list):
#     for item in list:
#         print(item, end=" ")  # If we write like this print(item, end="\n") then it will print each 
#                               # item of line on seperate line 
# print_len(heros)
# print(" ")
# print_len(cities)




# # Que 3 ->  WAF to find the factorial of n. (n is the parameter)

# n = int(input("Enter a number : "))

# def cal_fact(n):
#     fact = 1 
#     for i in range(1,n+1):
#         fact = fact * i
#     print(fact)
# cal_fact(n)




# # Que 4 ->  WAF to convert USD to INR 

# value = int(input("Enter USD value : "))

# def cal_inr(value):
#     inr_val = value * 83
#     print(value, "USD =",inr_val, "INR")
# cal_inr(value)








# [**] RECURSION IN PYTHON [*]



# # E.g - 

# n = int(input("Enter a number : "))

# def show(n):
#     if(n==0):    # Base case, the number till we want to perform recursion function
#         return
#     print(n)
#     show(n-1)
# show(n)



# # E.g - 

# def fact(n):
#     if(n==0 or n==1):
#         return 1
#     else:
#         return n * fact(n-1)
# print(fact(5))





# Practice Questions 


# # Que 1 ->  Write a recursive function to calculate the sum of first n natural numbers.

# def cal_sum(n):
#     if(n==0):
#         return 0
#     return cal_sum(n-1) + n
# sum = cal_sum(5)
# print(sum)




# # Que 2 ->  Write a recursive function to print all elements in a list/.
# #           Hint - Use list and index as parameters 


# def print_list(list,idx=0):
#     if(idx == len(list)):
#         return
#     print(list[idx])
#     print_list(list, idx+1)
    
# fruits = ["Mango","Litchi","apple","banana"]
# print_list(fruits)


