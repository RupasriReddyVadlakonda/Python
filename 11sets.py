'''# Set : Collection of unordered hetereogeneous elements 
# Immutable and no duplicate elements

s=set()
print(type(s))
s2 = {40,10,50,30,60}
print(s2)
# print(s2[0])  # Error

s = {10,5,2}
print(dir(s))
s.add(20)
print(s) 
s.clear()
print(s)

s1 = {10,40,20,30}
s2={50,10,60,20}
print(s2-s1)
print(s1-s2)
print(s1.difference(s2))
print(s1)
print(s2)
print(s1.difference_update(s2))
print(s1)
print(s2)
# Remove - will give error if the element to be deleted is not present
# pop - will give error if the element to be deleted is not present and removes random element 
# discard - will not give error if the element to be deleted is not present
s1 = {10,40,20,30}
s1.discard(100)
print(s1)

s1 = {10,40,20,30}
s2={50,10,60,20}
print(s1&s2)
print(s1)
print(s1.intersection_update(s2))
print(s1)  # s2 will be same


s1 = {100,40,200,30}
s2 = {50,10,60,20}
print(s1.isdisjoint(s2))  # Returns true if there is no same element in both the sets

s1 = {10,20}
s2={50,10,20,30}
print(s1.issubset(s2))  # Returns true if all elements of s1 are present in s2
print(s2.issuperset(s1))  # Returns true if all elements of s2 are present in s1

s = {10,20,30,40,50,30}
print(s.pop())
# print(s.remove(100))  # returns error is the element is not there
print(s.discard(100))   # will not return error if the element is not there
print(s)

s = {10,15,11,1,6,5}
s.update((100,150,120))
print(s)
'''
'''
# Write a program to print unique elements from a list
l = [10,11,15,13,11,12,10]
s = set(l)
for x in s:
    if l.count(x)==1:
        print(x,end=" ")

print("\n")
# Write a program to remove duplicate values and print in same ordere
l = [10,11,15,13,11,12,10]
# output should be: 10 11 15 13 12
l1 = list(map(int,input().split()))
l2 = []
for x in l1:
    if x not in l2:
        l2.append(x)
print(*l2)
print("\n")
'''
# using set
l1 = [10,11,15,13,11,12,10]
s = set()
for x in l1:
    if x not in s:
        s.add(x)
        print(x,end=" ")
print("\n")