# Bubble sort with iterations  implementation on python dynamically 
N = int(input("Enter number of elements: "))
A = list(map(int, input("Enter the elements: ").split()))

for i in range(N):
    swapped = False
    for j in range(N - i - 1):
        if A[j] > A[j + 1]:
            A[j], A[j + 1] = A[j + 1], A[j]
            swapped = True
    if not swapped:
        break   # already sorted

print(*A)


        


# if grandfather takes 10min, father takes 5 mins, daugter 2mins and son 1min 
# how will they cross the bridge in 17 mins?
# Solution:
# 1. Son and daughter cross the bridge (2 mins)
# 2. Son returns (1 min)
# 3. Grandfather and father cross the bridge (10 mins)
# 4. Daughter returns (2 mins)
# 5. Son and daughter cross the bridge (2 mins)
# Total time = 2 + 1 + 10 + 2 + 2 = 17 mins




