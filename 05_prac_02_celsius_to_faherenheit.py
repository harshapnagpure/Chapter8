#formula: c/5 = (f-32)/9
##Write a python program using function to convert celsius to fahrenheit.
##Solution1:
# def farh(cel):
    # return (cel*(9/5))+32
# c = 37
# f = farh(c)
# print("fahrenheit Temperature is " + str(f))


##Solution2:
def f_to_c(f):
    return 5*(f-32)/9
f = int(input("Enter temperature in F: "))
#print(f"{f_to_c(f)} C ")
c = f_to_c(f)
print(f"{round(c, 2)} C")