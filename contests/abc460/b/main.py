T = int(input())
cases = list(map(int, input().split()) for _ in range(T))

for case in cases:
    X_1, Y_1, R_1, X_2, Y_2, R_2 = case
    d = (X_1 - X_2)**2 + (Y_1 - Y_2)**2
    if d <= (R_1 + R_2)**2 and d >= (R_1 - R_2)**2:
        print("Yes")
    else:        print("No")
    