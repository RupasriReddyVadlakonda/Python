# collection: a group of elements stored as a single entity 
# list,tuple,set,dict
# list: collection of heterogeneous elements ,mutable,allows duplicate elements,ordered,indexed
# syntax: list_name = [element1, element2, element3,...]    

l = [10, 20.5, 'hello', True, 10]
print(l)
print(*l)  #unpacking (to remove square braces and commans)
l1=[]
for i range(5):
    elem = int(input("Enter element: "))
    l1.append(elem)

            # OR

l2 = [int(x) for x in input("Enter elements separated by space: ").split()]
l3=list(map(int,input().split()))
l4 = list(map(int, input("Enter elements separated by space: ").split()))