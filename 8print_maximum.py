l = list(map(int,input().split()))
max = l[0]
temp = 0
for i in range(1,len(l)):
    if max<l[i]:
        temp=max
        max=l[i]
    elif temp<l[i]:
        temp=l[i]
print(max,temp)