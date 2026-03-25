# N persons and M seats, 0 represents not occupied and 1 represents occupied. No two persons should be seate next to each other. Write a python program
n = int(input())
m = int(input())
l = list(map(int,input().split()))
count = 0
for i in range(len(l)):
    if(l[i]==0):
        if (i==0 or l[i-1]==0) and (i==len(l)-1 or l[i+1]==0):
            l[i]=1
            count+=1
if count>n:
    print("Yes")
else:
    print("No")
