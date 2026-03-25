# Reversing a given number
num = int(input("Enter a number: "))
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10

print("Reversed number:", rev)


# Factorial of n
n = int(input("Enter a number: "))
fact = 1
for i in range(1, n + 1):
    fact *= i

print("Factorial:", fact)


# Palindrome check
num = int(input("Enter a number: "))
original = num
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10

if original == rev:
    print("Palindrome number")
else:
    print("Not a palindrome number")


# Hollow Pyramid
n = 5
for i in range(1, n + 1):
    for j in range(1, n - i + 1):
        print(" ", end="")
    for j in range(1, 2 * i):
        if i == n or j == 1 or j == 2 * i - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()

