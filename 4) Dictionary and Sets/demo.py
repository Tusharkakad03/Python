

# # [1] Dictionary in Python # # 


# # eg - 1

# dict = {
#     "key" : "value" ,
#     "name" : "Tushar",
#     "Age" : 21 ,
#     "is_adult" : True ,
#     "marks" :  [89 , 97 , 95] ,
#     "Subjects" : ["Python" , "Javascript" , "Java"],    # A list can be included in dictionary 
#     "topics" : ("Dictionary", "Set"),                  # A tuple can also included in dictonary  
# }

# print(dict)
# print(type(dict))
# print(dict["name"])
# print(dict["Age"])
# print(dict["marks"])

# dict["name"] = "Kakad"   # We can assign new values in dictonary , because they are mutable 

# dict["College"] = "AVCOE"   # We can create a new key-value(entry) in dictonary 

# print(dict)



# # eg - 2   -> We can create an empty dictionary also and then add new values in dictionary .


# info = {}    
# info["name"] = "Tushar"  
# print(info)



# # # 1) Nested Dictionary 


# student = {

#     "name" : "Tushar" ,
#     "subjects" : {
#         "Physics" : 60 ,
#         "chemistry" : 66 ,
#         "math" : 78 ,
#         "Biology" : 75 ,
#     }
# }

# print(student)
# print(student["subjects"])
# print(student["subjects"] ["math"])




# # # 2) Type casting of dictionary


# student = {
#     "name" : "Tushar" ,
#     "age" : 21 ,
#     "subjects" : {
#         "Physics" : 60 ,
#         "chemistry" : 66 ,
#         "math" : 78 ,
#         "Biology" : 75 ,
#     }
# }

# print(list(student.keys()))    # Type catsted in list
# print(len(student))





# # # 2) Methods in Dictionary 



# student = {
#     "name" : "Tushar" ,
#     "age" : 21 ,
#     "city" : "Sangamner",
#     "subjects" : {
#         "Physics" : 60 ,
#         "chemistry" : 66 ,
#         "math" : 78 ,
#         "Biology" : 75 ,
#     }
# }


# # 1) Keys() - returns all keys 

# print(student.keys())


# # 2) vlaues() - returns all values 

# print(student.values())


# # 3) items() -> returns all (key,value) pairs in the form of tuples

# print(student.items())


# # 4) get() -> returns key according to value

# print(student["name"])     # if the key does not exists it will give output as "ERROR"
# print(student.get("name"))   # if the key does not exists it will give output as "None"


# # 5) update() -> Insert the specified items to the Dictionary 

# student.update({"college" : "AVCOE"})
# print(student)
#     # OR
# new_dict = {"mob" : 8287290891 , "degree" : "Engineering"}
# student.update(new_dict)
# print(student)





 

# # [2] Sets in Python # # 



# # eg - 1 


# collection = {1 , 2 , 3 , 4 , 5 , "Hello" , "world" , "Hello" , 2 , 8.99}

# print(collection)     # Here it will not print duplicate values 
# print(type(collection))
# print(len(collection))   # it will also not count duplicate values and give answer 8 instead 10 


# collection = {}     # syntax of empty Dictionary 
# null_set = set()    # syntax of empty set 





# # # 1) Set Methods 



# set = { 1 , 2 , 3 , 4 , 5 }


# # a) add(el) -> adds an element

# set.add(6)
# set.add(7)
# set.add(3)
# print(set)


# # b) remove(el) -> removes an element

# set.remove(6)
# set.remove(4)
# print(set)


# # c) pop() -> removes random value

# set.pop()
# print(set)


# # d) clear() -> empties the set 

# set.clear()
# print(set)


# # e) union() -> combine both set vaues and returns new 
# # f) intersection() -> combine common values of both sets and returns new 

# set1 = {1 , 2 , 3 , 4 , 5 , 6} 
# set2 = {4 , 2 , 5 , 8 , 7 , 9}

# print(set1.union(set2))
# print(set1.intersection(set2))







# # # Practice Questions # # 




# # Que 1 -> Store following word meanings in a python dictionary 


# info = {
#     "table" : [" a piece of furniture " , "List of facts and figures"] ,
#     "cat" : "a small animal" ,
# }

# print(info)





# # Que 2 ->  You are given a list of subjects for students. Assume one classroom is required for 
# #           1 subject. How many classrooms are needed by all students .


# subjects = {"python" , "java" , "C++" , "Python" , "javascript" , "java" , "python" , "java" , "C++", "C"}

# print("Classroom required for all subjects are : " , len(subjects) )





# # Que 3 ->  WAP to enter marks of 3 subjects from the user and store them in a dictionary. Start with
# #           an empty dictionary & add one by one, Use subjcets name as key & marks as values.



# marks = {}

# value = int(input("Enter phy marks : "))
# marks.update({"phy" : value})

# value = int(input("Enter chem marks : "))
# marks.update({"chem" : value})

# value = int(input("Enter math marks : "))
# marks.update({"math" : value})

# print(marks)







# # Que 4 -> Figure out a way store 9 & 9.0 as separate values in the set.(take help of built-in data types)

# # 1st way 

# values = {9 , 9.0}
# print(values)       # it will print only 9 as it consider 9 and 9.0 as same


# # 2nd way

# values1 = {9 , "9.0"}
# print(values1)


# # 3rd way 

# values2 = {
#     ("float",9.0), 
#     ("int", 9)
# }
# print(values2)

