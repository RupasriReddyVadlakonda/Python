# Dictionary - It is an collection of items
# Item - It is a pair of key & value 
# In this keys must be unique while values can be duplicates
# { } -> representation of dictionary
# It is ordered, subscriptable,mutable and indexed
d = {10:"Apple",20:"Banana",30:"Mango"}
print(d)
# print(d[0])  # KeyError - because dictionary is not indexed by position but by key
# indexing is not possible only subscripting is possible using keys
print(d[10])  # Accessing value using key
print(d.keys())  # To get all keys
print(d.values())  # To get all values

print(dir(d)) # To get all methods of the dictionary
print(d.clear()) # To clear the dictionary
print(d) # Empty dictionary

d = {10:"Apple",20:"Banana",30:"Mango"}
d1 = d.copy()
print(d1)


# d2=d.fromkeys({11,12,13})                   # Creating dictionary from keys with default value None
d2=d.fromkeys({11,12,13},"Orange")        # Creating dictionary from keys with default value Orange
print(d2)

print(d[10])  # Key must exist else it will give KeyError
# OR
print(d.get(10)) 

'''a = 10
b = 20
c = 30
t = (a,b,c)  # packing
x,y,z=t      # unpacking
print(x,y,z)'''

print(d.items()) # To get all items as list of items(tuples)
for k,v in d.items():
    print(k,":",v)

d = {10:"Apple",20:"Banana",30:"Mango"}
print(d.keys())
# print(d.pop(10)) # removes the item with key 10


# print(d.popitem())  # removes last item
d.setdefault(100,"Hero")
print(d)

d.update({15:"Ramu",16:"Raju"})
print(d)


from collections import Counter
# We can count each element in the dictionary  
# To print frequency of each element in the given set
d = {1,2,3,4,5,5,1,2,3,1,2,4,6,7,5,4,3}
c = Counter(d)
print(c)

