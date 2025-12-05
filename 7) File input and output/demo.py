

# [1] Eg - How to read a file 


# f = open("7) File input and output\demo.txt","r")

# # data = f.read()
# # print(data)        # Used to print all data together

# line1 = f.readline()   # used to read 1 line at a time ( first line )
# print(line1)

# line2 = f.readline()
# print(line2)

# f.close()





# # [2] How to write a file 



# # Ovewrites data into file

# f = open("7) File input and output\demo.txt", "w")
# f.write("I want to learn Cloud")
# f.close()



# # Append data into file

# f = open("7) File input and output\demo.txt", "a")
# f.write("\nThen i will move to Devops")
# f.close()



# # If file not exist ther, "a" and "w" will create the file and open that file for us 

# f = open("7) File input and output\sample.txt","w")
# f.close()




#[3]  with syntax  - another way to read and write file


# # Read file with syntax

# with open("7) File input and output\demo.txt","r") as f:
#     data = f.read()
#     print(data)



# # Write file with syntax

# with open("7) File input and output\demo.txt","w") as f:
#     f.write("New data")





# # [4] Deleting a file


# import os

# os.remove("test.txt")







# [*] Practice Questions



# Que 1 ->  Create a new file "practice.txt" using python. Add the following data in it:
            # Hi Everyone
            # We are learning File I/OSError
            # using Java
            # I like programming in Java

# # File creation

# with open("practice.txt", "w") as f:
#     f.write("Hi everyone\nWe are lwarning file I/O\n")
#     f.write("using java\nI like programming in java.")



# # Que 1 -> WAF that replace all occurrences of java with python in above file 


# with open("practice.txt","r") as f:
#     data = f.read()

# new_data = data.replace("java","python")
# print(new_data)

# with open("practice.txt","w") as f:
#     f.write(new_data)




# # Que 2 -> Search if the word "learning" exists in the file or not.

# word = "learning"

# with open("practice.txt","r") as f:
#     data= f.read()
#     if(data.find(word) != -1 ):
#         print("found")
#     else:
#         print("Not found")


# # using function 

# def check_for_word():

#     word = "learning"

#     with open("practice.txt","r") as f:
#         data= f.read()
#         if(data.find(word) != -1 ):
#             print("found")
#         else:
#             print("Not found")

# check_for_word()




# # Que 3 ->  WAF to find in which line of the file does the word "learning" occur first.
# #           print -1 if word not found 



# def check_for_word():

#     word = "learning"

#     with open("practice.txt","r") as f:
#         data= f.read()
#         if(data.find(word) != -1 ):
#             print("found")
#         else:
#             print("Not found")


# def check_for_line():

#     word = "learning"
#     data = True
#     line_no = 1

#     with open("practice.txt","r") as f:
#         while data:
#             data = f.readline()
#             if(word in data):
#                 print(line_no)
#                 return
#             line_no += 1

#     return -1

# print(check_for_line())




# # Que 4 -> From a file containing numbers separated by comma, print the count of even numbers.


# count = 0 

# with open("practice.txt","r") as f:
#     data = f.read()
    
#     nums = data.split(",")
#     for val in nums:
#         if(int(val) % 2 == 0):
#             count += 1
# print(count)







