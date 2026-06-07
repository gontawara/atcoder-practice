H, W = map(int, input().split())

if H == 1 and W == 1:
    print(0)
else:
    for i in range(H):
        for j in range(W):
            count = 0
            if i == 0 :
                count += 1
            if i == H - 1:
                count += 1
            if j == 0:
                count += 1
            if j == W - 1:
                count += 1
            print(4 - count, end='')
            if j != W - 1:
                print(' ', end='')
        print()
