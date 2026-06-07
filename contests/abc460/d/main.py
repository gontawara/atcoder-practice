H, W = map(int, input().split())
S = list(list(input()) for _ in range(H))
S_number = list(list(0 if S[i][j] == "." else 1 for j in range(W)) for i in range(H))

previous_S = S_number
for _ in range(10**100):
    for x in range(H):
        for y in range(W):
            if S_number[x][y] == 1:
                for i in range(-1, 2):
                    for j in range(-1, 2):
                    if 0 <= x+i < H and 0 <= y+j < W and S_number[x+i][y+j] == 0:
                        S_number[x+i][y+j] = 2