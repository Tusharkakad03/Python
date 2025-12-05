

# #  Loops in Python # # 




# # [1] While Loop # # 


# # Eg - 1

# count = 1 
# while count <= 5 :
#     print("Hello")
#     count += 1 
# print(count)


# # Eg - 2

# i=1 
# while i<=5:
#     print("Python" , i)
#     i+=1
 

# # Eg -3 ->  Reverse loop 

# i=5 
# while i>=1:
#     print(i)
#     i-=1




# #  Practice Questions - While Loop  # # 



# # Que 1 -> print numbers from 1 to 100 

# num = 1 
# while num <=100:
#     print(num)
#     num += 1 

 

# # Que 2 -> print numbers from 100 to 1 

# num = 100 
# while num >=1:
#     print(num)
#     num -= 1 



# # Que 3 -> print multiplication table of a number n 

# num = int(input("Enter a number which table do u want : "))
# i = 1 

# while i<=10:
#     print(num*i)
#     i+=1



# # # Que 4 -> print following tuple values using loop -> [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# i = 0 

# while i <=len(nums) :
#     print(nums[i])
#     i += 1 



# # # Que 5 -> Search for a number X in given tuple using Loop -> [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# nums =[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# find = int(input("Enter which number do u want to search : "))
# i = 0 

# while i < len(nums):
#     if(nums[i] == find):
#         print("Found at index" , i)
#     i += 1 






# # [2] Break & Continue # # 




# # Eg - 1  -> Break 


# i = 1 
# while i<=5 :
#     print(i)
#     if(i==3):
#         break    # It will print till 3 and then break the execution 
#     i+=1



# # Eg - 2   -> Continue 


# i=1
# while i<=10:
#     if(i==3):
#         i=i+1
#         continue    # it will skip 3 and print all others 
#     print(i)
#     i+=1



# # 1) Odd Numbers 
    
# i=1
# while i<=10:
#     if(i %2 == 0):
#         i=i+1
#         continue    # it will skip odd numbers and print all others 
#     print(i)
#     i+=1



# # Even Numbers 
    
# i=1
# while i<=10:
#     if(i %2 != 0):
#         i=i+1
#         continue    # it will skip even numbers and print all others 
#     print(i)
#     i+=1







# # # [3] For Loop # # 



# # Eg - 1 

# nums = [1 , 2 , 3 , 4 , 5]
# for val in nums :
#     print(val)


# # Eg - 2 
    
# veggies = ["potato" , "onion" , "ladyfinger" , 'cucumber']
# for val in veggies :
#     print(val)


# # Eg - 3 

# tup = (1,2,3,4,5,6,7)
# for num in tup:
#     print(num)


# # eg - 4 

# str = "Tushar_Kakad"
# for char in str :
#     print(char)


# # Eg - 5 -> for - else

# str = "Tushar_Kakad"
# for char in str :
#     print(char)
# else:
#     print("END")



# # For - else can be used in required cases : such as in below case "END" statement will execute only
# #       after the for loop completion , But if we dont use else condition then it will execute
# #       directly after break statement .


# str = "Tushar_Kakad"
# for char in str :
#     if(char == "K"):
#         print("K found")
#         break
#     print(char)
# else:
#     print("END")





# # Practice Question - For Loop # # 
 


# # Que 1 ->  print the elements of the following list using a loop 
# #           [1,4,9,16,25,36,49,64,81,100]

# nums =  [1,4,9,16,25,36,49,64,81,100]

# for el in nums:
#     print(el)




# # Que 2 ->  Search for a number X in this tuple using loops
# #           [1,4,9,16,25,36,49,64,81,100]


# nums = (1,4,9,16,25,36,49,64,81,100,25)
# find = 25
# idx= 0

# for el in nums:
#     if(find == el):
#         print("Number found at index at ", idx)
#     idx += 1 





# # range() ->  range function returnd a sequence of numbers starting from 0 by default and increments 
# #             by 1(by deafault) and stops before a specified number.
# #             range(start ? , stop , step ?)


# seq = range(5)
# for i in seq:
#     print(i)

#     # OR

# for i in range(10):
#     print(i) 




# # Different ways to write range() function 


# for i in range(10):   # range(stop)
#     print(i)


# for i in range(2,10):   # range(start, stop)
#     print(i) 


# for i in range(1,10,2):   # range(start, stop, step)  This will also print odd number
#     print(i)


# for i in range(2,10,2):     # This will print even numbers 
#     print(i)





# # Practice Questions


# # Que 1 ->  print numbers from 1 to 100

# for i in range(1,101):
#     print(i)


# # Que 2 -> Print numbers from 100 to 1 

# for i in range(100, 0, -1):
#     print(i)


# # Que 3 -> print the multiplication table of a number n

# n = int(input('Enter a number : '))

# for i in range(1,11):
#     print(n*i)






# pass Statement ->  pass is a null statement that does nothing. It is used as a placeholder for future code


# for i in range(5):
#     #empty
# print("some useful work ")     # It will give error as expected an indented block after 'for' statement


# for i in range(5):
#     pass
# print("some useful work ")     # It will work now 





# # practice question 


# # Que 1 -> WAP to find the sum of first n natural numbers. (using while)

# n = int(input("Enter a number till you want sum : "))
# sum = 0
# i=1

# while i<=n:
#     sum += i
#     i += 1
# print(sum)


# n=5
# sum=0
# for i in range(1, n+1):
#     sum += i
# print(sum)



# # Que 2 ->  WAP to find the factorial of first n numbers. (using for)


# n = 5 
# fact = 1
# i = 1
# while i<=n :
#     fact = fact * i 
#     i = i + 1
# print("Factorial of a given number is : ", fact) 



# n = int(input("Enter a number : "))
# fact = 1 

# for i in range(1, n+1):
#     fact = fact * i 
# print("Factorial of a given number is : ", fact) 
