# def factorial(n):
#     if (n==0 or n==1):
#         return 1
#     return n*factorial(n-1)
# n = int(input(f"Enter a number: "))
# print(f"Factorial of number: {factorial(n)}")

## *Question 1 (Very Basic)
##Write a Python program to take a number from the user and print whether the number is even or odd.
# n =int(input("Enter a number: "))
# if n%2==0:
#     print("Even")
# else:
#     print("Odd")

##Question 2 (Basic – Slightly Logical)
##Write a Python program to take two numbers from the user and print the greater number.
##If both numbers are equal, print "Both are equal".
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))
# if num1>num2:
#     print("num1 is greater than num2")
# elif num2>num1:
#     print("num2 is greater than num1")
# else:
#     print("Both are equal")


##Question 3 (Basic Coding – Conditions)
##Write a Python program to take a number from the user and check whether it is:
##Positive, Negative Or Zero
# num = int(input("Enter a number: "))
# if num>0:
#     print("Positive")
# elif num<0:
#     print("Negative")
# else:
#     print("Zero")

##Question 4 (Basic + Loop)
##Write a Python program to print numbers from 1 to 10 using a for loop
# for i in range(1, 11):
#     print(i)

##Question 5 (Basic Loop + Condition)
##Write a Python program to print all even numbers from 1 to 20.
# for i in range(1, 21):
#     if i%2==0:
#         print(i)

##or:
# for i in range(2, 21, 2):
#     print(i, end=" ")

##Question 6 (Basic + Loop + Variable)
##Write a Python program to calculate the sum of numbers from 1 to 5.
# total = 0
# for i in range(1, 6):
#     total += i
# print("Sum = ",total)
    

##Question 7 (Basic – String)
##Write a Python program to take a string from the user and print its length.
# s = input("Enter a string: ")
# print("Length =", len(s))

##Question 8 (Basic + String Logic)
##Write a Python program to check whether a given string is empty or not.
##(If length is 0 → print "Empty", else print "Not Empty")
# s = input("Enter a string: ")
# if len(s)==0:
#     print("Empty")
# else:
#     print("Not Empty")
'''
if not s:
    print("Empty")
else:
    print("Not Empty")
'''

##Question 9 (Basic – Function)
##Write a Python function named square that takes one number as a parameter and returns its square.
# def square(a):
#     return a*a
# print(square(5))

##Question 10 (Basic – List)
##Write a Python program to create a list of 5 numbers and print the largest number from the list.
# numbers = [12, 34, 22, 67, 85]
# largest = numbers[0]
# for num in numbers:
#     if num > largest:
#         largest = num
# print("Largest number:", largest)


##Challenge Question 11
##Write a Python program to count how many vowels are there in a given string (case insensitive).

# text = input("Enter a string: ")
# text = text.lower()
# vowels = "aeiou"
# count = 0
# for char in text:
#     if char in vowels:
#         count += 1
# print("Number of vowels:", count)

##Challenge Question 12
##Write a Python program to print the Fibonacci sequence up to n terms, where n is input by the user.
# n = int(input("Enter the number of terms: "))
# a, b = 0, 1
# if n <= 0:
#     print("Please enter a positive integer.")
# elif n == 1:
#     print("Fibonacci sequence up to 1 term:")
#     print(a)
# else:
#     print(f"Fibonacci sequence up to {n} terms:")
#     count = 0
#     while count < n:
#         print(a, end=" ")
#         a, b = b, a + b
#         count += 1

##Question 13 (Basic + List + Condition)
##Write a Python program to take a list of numbers from the user (comma separated) and print the sum of only the positive numbers in the list.

# numbers_input = input("Enter numbers separated by commas: ")
# numbers = [int(num.strip()) for num in numbers_input.split(',')]
# positive_sum = 0
# for num in numbers:
#     if num > 0:
#         positive_sum += num
# print("Sum of positive numbers:", positive_sum)


# # Take input from the user
# text = input("Enter a string: ")

# # Initialize an empty dictionary to store frequencies
# frequency = {}

# # Loop through each character in the string
# for char in text:
#     if char in frequency:
#         frequency[char] += 1  # Increment count if already in dictionary
#     else:
#         frequency[char] = 1   # Initialize count if not in dictionary

# # Print the frequency of each character
# print("Character frequencies:")
# for char, count in frequency.items():
#     print(f"'{char}': {count}")


