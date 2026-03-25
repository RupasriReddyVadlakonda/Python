# Binary Search Implementation
n, k = map(int, input().split())
A = list(map(int, input().split()))
low, high = 0, len(A) - 1
temp = 0
while low <= high:
    mid = (low + high) // 2
    print(low, high, mid)
    if A[mid] == k:
        temp = 1
        break
    elif A[mid] < k:
        low = mid + 1
    else:
        high = mid - 1
if temp == 0:
    print("False")
else:
    print("True")


