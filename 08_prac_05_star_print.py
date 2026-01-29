##Write a python function to print first n lines of the follong pattern.
##Solution1:
# n = 3
# for i in range(n):
#     print("*" * (n-i))# print * n-i times

##Solution2:
def pattern(n):
    if(n==0):
        return 
    print("*" *n)
    pattern(n-1)

pattern(3)