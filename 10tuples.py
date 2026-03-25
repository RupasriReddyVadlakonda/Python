# tuple : Collection of ordered hetereogeneous elements 
# It is immutable
# Duplicates are allowed 

t = (10,20,30)
print(type(t))
t1 = (15,)
print(type(t1))
print(t[1])
# t[0]=100 # Type error --> immutable
 
t2 = (10,20,30)
t3 = t1 + t2
print(t3)


t = (10,11,12,13,14,10,11,10,10)
print(dir(t))
print(t.count(10))
print(t.index(12))

