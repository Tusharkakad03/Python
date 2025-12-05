

# # # Guess the number 


# import random 

# target = random.randint(1, 100)

# while True:
#     userChoice = int(input("Guess the target : "))
#     if(userChoice == target):
#         print("Success : Correct Guess !! ")
#         break
#     elif(userChoice < target):
#         print("Your number was too small. Take a bigger guess...")
#     else:
#         print("Your number was too big, Take a smaller guess...")

# print("------GAME OVER------")






# # # Random password generator 


# import random
# import string

# pass_len = 10
# charValues = string.ascii_letters + string.digits + string.punctuation

# password = ""
# for i in range(pass_len):
#     password += random.choice(charValues)

# print("Your random password is : ", password)

