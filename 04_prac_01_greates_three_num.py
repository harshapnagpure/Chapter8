##write a program using function to find greatest of three numbers.
##Solution1:
# def maximum(num1, num2, num3):
#     if(num1>num2):
#         if(num1>num3):
#             return num1
#         else:
#             return num3
#     else:
#         if(num2>num3):
#                 return num2
#         else:
#                 return num3
# m = maximum(3, 5, 2)
# print("The value of the maximum is " + str(m))        

##Solution2:
def greatest(a, b, c):
    if(a>b and a>c):
       return a
    elif(b>a and b>c):
       return b
    elif(c>b and c>a):
       return c
a = 1
b = 23
c = 3
print(greatest(a, b, c))
