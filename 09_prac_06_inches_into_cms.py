
#convert inche to cm
def cm(inch):
    return inch*2.54
i = float(input("Enter inches: "))
f = cm(i)
print("The value of inches in cms is: ", f)