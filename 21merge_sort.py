# write code for merge sort dynamcally in python without making use of functions divide elements in equal parts then solve each half 
n, m = map(int, input("Enter number of elements and dummy value: ").split())
A = list(map(int, input("Enter the elements: ").split()))

mid = n // 2
L, R = sorted(A[:mid]), sorted(A[mid:])
merged = []

while L and R:
    merged.append(L.pop(0) if L[0] < R[0] else R.pop(0))
merged.extend(L + R)

print("Sorted array is: ", merged)



# give me inputs to test the code
# Input:
# 5 0
# 38 27 43 3 9
# Output:
# Sorted array is:  [3, 9, 27, 38, 43]
