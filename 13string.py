'''# String - sequence of characters represented in single or double quotes 
s = input("Enter a string: ")
print(s)
print(dir(s))

l = s.split()
print(l)

# characters -> to change the entire string into lower case or upper case 
print(s.lower())
print(s.upper())
print(s.capitalize())
print(s.title())
print(s.count('a'))  # to count number of occurrences of a character in the string
print(s.find('a'))   # to find the first occurrence of a character in the string
print(s.replace('a','X'))  # to replace a character with another character
print(s.startswith('A'))  # to check whether the string starts with a particular character
print(s.endswith('z'))    # to check whether the string ends with a particular character


s = input()
voewls = 'aeiouAEIOU'
for char in s:
    if char in voewls:
        print(char, end=" ")
'''
'''# Write a program to print frequency of each character in a string

# Using counter
from collections import Counter
s = input("Enetr a string: ")
c = Counter(s) 
for k,v in c.items():
    print(k,":",v)


# Without using counter
s = input("Enter a string: ")
d = {}
for char in s:
    if char not in d:
        d[char]=1
    else:
        d[char]=d.get(char)+1
for k,v in d.items():
    print(k,":",v)
'''
'''# Write a program to print the frequency of vowels in a string without using counter
s = input("Enter a string: ")
vowels = 'aeiouAEIOU'
d = {}
for char in s:
    if char in vowels:
        if char not in d:
            d[char]=1
        else:
            d[char]=d.get(char)+1
for k,v in d.items():
    print(k,":",v)'''

# Write a program to print first n characters and last n characters should swap places
s = input("Enter a string: ")
n = int(input("Enter n: "))
s1 = s[:n]
s2 = s[-n:]
s3 = s[n:-n]
s_new = s2 + s3 + s1
print(s_new)
