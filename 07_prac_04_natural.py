#recursive function in Python to calculate the sum of the first n natural number
##Solution1:
def sum_natural(n):
    if n == 1:           # Base case: sum of first 1 number is 1
        return 1
    else:
        return n + sum_natural(n - 1)  # Recursive call

# Example usage:
n = int(input("Enter a number: "))
print("Sum of first", n, "natural numbers is:", sum_natural(n))


##Solution2:
# def sum(n):
#     if n == 1:
#         return 1
#     return sum(n-1) + n
# print(sum(4))