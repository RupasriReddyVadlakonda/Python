'''# Recursion means a function calling itself to solve a smaller instance of the same problem until it reaches a base case.
def test(n):
    if n<=5:
        print(n)
        test(n+1)  #recursive call
test(1)  #initial call

def test(n):
    if n<5:
        test(n+1)
    print(n,end=" ")
test(1)

print("\n")
def test(n):
    print(n,end=" ")
    if n<3:
        test(n+1)
        print(n,end=" ")
test(1)

print("\n")


# Write a program to return factorial of n using recursion
def factorial(n):
    if n==1:
        return 1
    else:
        return n*factorial(n-1)
n = int(input("Enter a number: "))
print("Factorial:", factorial(n))

# Write a program to return sum of digits of a number using recursion
def sum_of_digits(n):
    if n==0:
        return 0
    return n%10 + sum_of_digits(n//10)
n = int(input("Enter a number: "))
print("Sum of digits: ",sum_of_digits(n))

import math
print(dir(math))

from math import *
print(ceil(5.5))
print(floor(5.5))
print(sqrt(25))
print(factorial(5))
print(pow(2,3))
print(gcd(12,15))
print(lcm(12,15))   

print("\n")
import random
print(dir(random))

from random import *
print(random())  #0.0 to 1.0
print(randint(1,100))  #1 to 100
print(choice(['apple','banana','mango']))
print(choices(['apple','banana','mango'],k=2))
print(randrange(1,10,2))  #odd numbers between 1 to 10
print(shuffle(['a','b','c','d','e']))
print("\n")

'''
# Write a program to generate 6-gigit otp using random module
from random import *
for i in range(6):
    print(randint(0,9),end=" ")

print("\n")

# Write a program to print a random password of length 8 consisting of uppercase, lowercase, digits and special characters
s = 'qwertyuiopasdfghjklzxcvbnm'
s+="0123456789"
s+="QWERTYUIOPASDFGHJKLZXCVBNM"
s+="!@#$%^&="
for i in range(5):
    print(choice(s),end=" ")

