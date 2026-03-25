# Time complexity : The amount of time taken by an algorithm to run as a function of the length of the input.
# Types of notations:
# 1. Big O notation : It is used to represent the upper bound of the time complexity of an algorithm. It gives the worst-case scenario of the algorithm.
# Eg: O(1), O(n), O(n^2), O(log n), O(n log n)

# 2. Omega notation : It is used to represent the lower bound of the time complexity
# Eg: Ω(1), Ω(n), Ω(n^2), Ω(log n), Ω(n log n)

# 3. Theta notation : It is used to represent the average time complexity of an algorithm.
# Eg: Θ(1), Θ(n), Θ(n^2), Θ(log n), Θ(n log n)


# Define time complexity?
# It is defined as rate at which time taken increases with respect to n input size 

# Write a program to print index of x in a list?


'''print("Enter elements of the list: ")
l = list(map(int,input().split()))
x = int(input("Enter x value: "))
temp = 0
count = 0     # compute numebr of iterations
for i in range(len(l)):
    count+=1    
    if x==l[i]:
        print("Index: ",i)
        temp = 1
        break
print("Count: ",count)
if temp == 0:
    print("Element not found")'''

# Time complexity of linear search is O(1) - best case, O(n) - worst case, O(n\2) - average case

# Binary search 
print("Enter elements of the list: ")
l = list(map(int,input().split()))
x = int(input("Enter x value: "))
temp = -1
count = 0    # used to compute number of iterations 
low, high = 0, len(l)-1
while low<=high:
    count+=1
    mid = (low + high)/2
    if l[mid]==x:
        print("Element found at ",mid)
        temp = 1
    elif l[mid]>x:
        high = mid-1
    else:
        low = mid+1
if(temp==-1):
    print("Element not found!")
else:
    print("Count: ",count)