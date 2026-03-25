# To get repeated statement for n times but not continuous to get randomly we use functions
# eg: def hero() // called function
#     print("pqrs") // funtion defin ition
#     print("abcd")
# hero() //calling function
# print("1234")
#hero()
#print("XYZ")
# output:
# pqrs
# abcd
# 1234
# pqrs
# abcd
# XYZ




def reverse_number(num):  
    rev = 0
    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num //= 10
    return rev

# Write a program to return factorial of a number
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact
n = int(input("Enter a number for factorial: "))
print("Factorial:", factorial(n))  #actual parameters


# Write a python program to return sum of digits 
def sum_of_digits(num):
    total = 0
    while num > 0:
        digit = num % 10
        total += digit
        num //= 10
    return total
num = int(input("Enter a number to sum its digits: "))
print("Sum of digits:", sum_of_digits(num)) 


# Write a python program to check whether a number is palindrome or not
def is_palindrome(num):
    original = num
    rev = 0
    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num //= 10
    return original == rev
num = int(input("Enter a number to check palindrome: "))
if is_palindrome(num):
    print("Palindrome number")
else:
    print("Not a palindrome number")



