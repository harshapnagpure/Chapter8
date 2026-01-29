def percent(marks):
    return ((marks[0] + marks[1] + marks[2] + marks[3])/400)*100


marks1 = [45, 78, 86, 77]
percentage1 = (sum(marks1)/400)*100

marks2 = [49, 88, 76, 47]
percentage2 = (sum(marks2)/400)*100
print(percentage1, percentage2)
