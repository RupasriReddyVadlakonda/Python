'''print("Hello, Amrutha and Harshitha!")

a = 10
print(type(a))

# write a program to check whether given numebr is even or odd
a = int(input("Enter a number:"))
if a%2==0:
    print("Even")
else:
    print("Odd");

# Program to print the sequence no of odd or even
a = int(input("Enter a number:"))
n = int(input("Enter a number:"))
for i in range(n):
    if(i*2==0):
        print("Even")
    else:
        print("Odd")

""" 
0000
0001
0010
0011
0100
0101
0110
0111
1000

"""

# write a program to check whether given number is even or odd without using modulus operator
n = int(input("Enter a number: "))
if (n&1)==0:
    print(f"{n} is a even number")
else:
    print(f"{n} is a odd number")'''


'''# write a program to check whether 2^nth bit is a set bit or not
num = int(input("Enter a number: "))
n = int(input("Enter bit 0-7: "))
if(1<<n)&num!=0:
    print(f"{n} bit is ON")
else:
    print(f"{n} bit iss OFF")'''

# write a program to print the grade if avg>90 A grade, avg>80 B grade, avg >70 C, avg>60 D, avg >50 E and avg<50 Fail
# we use map function to take n no of inputs in single line separated by space

'''e,m,s,so,h=map(int,input().split())
avg = (e+m+s+so+h)/5
print("Avgerage marks are: ",avg)
if avg >90:
    print("A grade")
elif avg>80:
    print("B grade")
elif avg>70:
    print("C grade")
elif avg>60:
    print("D grade")
elif avg>50:
    print("E grade")
else:
    print("You are failed")'''

for i in range(7):
    print(i)

for i in range(1,7):
    print("abcd",end=" ")
print("\n")

# getting 5 times
# 12345 for 5 times

# printing square with * 
print("Square")
for i in range(1,6):     #rows
    for j in range(1,6): #columns
        print("*",end=" ")
    print()


# printing hallow square 
print("Hallow square")
for i in range(1,6):
    for j in range(1,6):
        if i==1 or i==5 or j==1 or j==5:
            print("*",end=" ")
        else:
            print(" ",end = " ")
    print()


# printing right angle triangle
# *
# * *
# * * * 
# * * * * 
# * * * * * 
print("Right angle triangle:")
for i in range(1,6):
    for j in range(1,i+1):
        print("*",end=" ")
    print()

print("\n")
for i in range(1,6):
    for j in range(1,6):
        if i==5 or j==1 or j==5:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()


print("Hallow right angled triangle(upper triangle)")
for i in range(1,6):
    for j in range(1,i+1):
        if j==1 or i==5 or i==j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()


print("Hallow right angled triangle(lower triangle)")
print("\n")
for i in range(5,0,-1):
    for j in range(1,i+1):
        if j==1 or i==5 or i==j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()


print("Pyramid")
for i in range(1,6):
    for s in range(5-i):
        print(" ",end =" ")
    for j in range(1,i*2):
        print("*",end=" ")
    print()
        
# codedpad.com - Aimlghau
