N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

Flag = True
for i in range(N):
    if B[A[i]-1] != i+1:
        Flag = False
        break

if Flag:
    print("Yes")
else:
    print("No")