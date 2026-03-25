l1 = [10,20,30,40]
print(l1)
print(dir(l1))
l2=l1   
l1=l1+l2   #change in l1 will reflect in l2. This is called aliasing effect
l2.append(50)
print(l1)
print(l2)
l1.clear()
print(l1)
l1.extend(l2)
print(l1)

print("\n")
l1=[10,20,30,10,40,50,10]
print(l1.index(10,1))
l1.index(10)
print(l1)

print("\n")
l1.insert(2,100)
print(l1)




l1=[10,20,30,40]
l3 = list()
l3=l1.copy()    # aliasing effect 
l3[0]=100
print(l1)
print(l3)

l3.append(50)
print(l1)
print(l3)

'''l1=[10,20,30,40]
print(l1.remove(100))  # This returns an error
print(l1)'''

l1 = [10,20,30,40]
l1[::-1]  # It wouldn't be updated 
print(l1)  # 10 20 30 40 
l1.reverse()
print(l1) # 40 30 20 10 

l1 = [40,20,10,30]
l1.sort()   # Gets sorted in ascending order 
print(l1)

# To sort in descending order
l1.sort(reverse=True)
print(l1)

# Write a program to print second maximum of a list
l1 = [30,20,50,70,40,10,60,80]  # 70
l1=[40,20,10,30] # 30
l1=[10,20,50,30,40,60] #50
# l2 = [x**x for x in range(10)]
l1.sort(reverse=True)
print(l1[1])

# Dynamically input lists
l1 = list(map(int,input("Enter numbers: ").split()))
l2.sort(reverse=True)
print(l2[1])
print(l2)



