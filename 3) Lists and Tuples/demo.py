
# # [1] LISTS in Python # #  -> Equivalent as Array 



# # eg - 1

# marks = [10,20,30,40,50]
# print(marks)
# print(type(marks))
# print(marks[0]) 
# print(marks[1])
# print(len(marks))


# # eg - 2 

# student = ["Virat" , 90 , "Mumbai" ]
# print(student)



# eg - 3  ( Strings - Immutable in Python ,, Lists - Mutable in Python )

# str = "hello"
# str[0] = "a" 
# print(str)    # it will give ERROR -> 'str' object does not support item assignment but 
#               # it is possible in Lists .


# student = ["Virat" , 18 , "Mumbai" ]
# print(student)
# student[0] = "Kohli"
# print(student)




# # #  1) List Slicing # # 


# marks = [87 , 36 , 65 , 72 , 96 , 54 ]
# print(marks[1:4])
# print(marks[:5])
# print(marks[3:])
# print(marks[-4:-1])




# # 2) List Methods # # 


# # 1) append -> adds one element at the end 

# list = [87 , 36 , 65 , 72 , 96 , 54 ]
# list.append(98)
# print(list)


# # 2) sort -> sort in ascending order

# list = [87 , 36 , 65 , 72 , 96 , 54 ]
# list.sort()
# print(list)


# # # 3) sort(reverse=True) -> sort in descending order

# list = [87 , 36 , 65 , 72 , 96 , 54 ]
# list.sort(reverse = True)
# print(list)
# list2 = ["banana" , "apple" , "mango"]   # it also sort characters and words also
# list2.reverse()
# print(list2)




# # # 4) reverse() -> reverse the list
 
# list = [87 , 36 , 65 , 72 , 96 , 54 ]
# list.reverse()
# print(list)



# # # 5) insert(idx , el)  -> insert element at particular position 

# list = [87 , 36 , 65 , 72 , 96 , 54 ]
# list.insert(2 , 99)
# print(list)



# # # 6) remove() -> remove first occurrence of element 

# list = [87 , 36 , 65 , 72 , 96 , 54 ]
# list.remove(36)
# print(list)



# # # 7) pop(idx) -> remove element at idx

# list = [87 , 36 , 65 , 72 , 96 , 54 ]
# list.pop(1)
# print(list)







# # [2] Tuples in Python # # 



# tup = (2 ,3 ,1 ,5 ,7 )
# print(tup[2])
# tup[1] = 4      #  Not possible because tuples are immutable in python


# # tup = ()     # Empty tuples 
# tup = (1,) 
# tup1 = (1,2,3,4,5)
# print(tup)
# print(type(tup))



#  # # 1) Tuples Slicilng 

# tup = (1,2,3,4,5)
# print(tup[1:3])




# # 2) Tuples Methods 


# # a) index(el) -> return index of first occurrence

# tup = (1,2,3,4,5)
# print(tup.index(4))


# # b) count(el)  -> Count total occurrence 

# tup = (1,2,3,4,1,3,2,3,2,5,1)
# print(tup.count(2))






# # Practice Questions # # 


# # Que 1 ->  WAP to ask user to enter names of their 3 favourite movie name & store them in a list 

# list = []
# movie1 = input("Enter your favourite movie name : ")
# movie2 = input("Enter your favourite movie name : ")
# movie3 = input("Enter your favourite movie name : ")
# list.append(movie1)
# list.append(movie2)
# list.append(movie3)
# print(list)

#        # OR

# #   list.append(input("Enter movie name : ")) 




# # Que 2 -> WAP to check if a list contains a palindrome of elements 


# list = [1,2,3,2,1]
# #list = ["m","a","m"]

# list_cpy = list.copy()  
# list_cpy.reverse()
# print(list_cpy)

# if(list_cpy == list):
#     print("Given list is palindrome")
# else:
#     print("Given list is not palindrome")





# # Que 3 -> WAP to count the number of students with the "A" grade in the following tuple .


# tup = ("C","D","A","A","B","B","A")
# print(tup.count("A"))

    


# # Que 4 -> Store the above values in a list & sort them from "A" to "D"


# list = ["C","D","A","A","B","B","A"]
# list.sort()
# print(list)
