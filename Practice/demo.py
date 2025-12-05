


# nums =[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# find = int(input("Enter which number do u want to search : "))
# i = 0 

# while i < len(nums):
#     if(nums[i] == find):
#         print("Found at index" , i)
#     i += 1 


def fact(n):
    if (n==0 or n==1):
        return 1
    else:
        return fact(n-1) * n

print(fact(5))