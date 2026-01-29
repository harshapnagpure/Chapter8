##Write a python function to print multiplication table of a given number.
##Solution1:

# def multi_table(num):
#     for i in range(1, 11):
#         print (num, "x", i, "=", num*i)
# num = int(input("Enter a number: "))
# multi_table(num)

##Solution2:
def multiply(n):
    for i in range(1, 11):
        print(f"{n} X {i} = {n*i} ")
multiply(5)