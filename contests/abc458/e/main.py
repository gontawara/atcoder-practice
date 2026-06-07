X_1, X_2, X_3 = map(int, input().split())
max_steps = X_1 + X_2 + X_3


count = 0
def DFS(n, steps, X_1, X_2, X_3):
    global max_steps
    if steps == max_steps:
        global count
        count += 1
        return 
    else:
        if n == 1:
            if X_1 > 0:
                X_1 -= 1
                DFS(1, steps+1, X_1, X_2, X_3)
            if X_2 > 0:
                X_2 -= 1
                DFS(2, steps+1, X_1, X_2, X_3)
            return
        elif n == 2:
            if X_1 > 0:
                X_1 -= 1        
                DFS(1, steps+1, X_1, X_2, X_3)
            if X_2 > 0:
                X_2 -= 1
                DFS(2, steps+1, X_1, X_2, X_3)
            if X_3 > 0:
                X_3 -= 1
                DFS(3, steps+1, X_1, X_2, X_3)
            return
        else:
            if X_2 > 0:
                X_2 -= 1
                DFS(2, steps+1, X_1, X_2, X_3)
            if X_3 > 0:
                X_3 -= 1
                DFS(3, steps+1, X_1, X_2, X_3)
            return
    
DFS(1, 0, X_1, X_2, X_3)
DFS(2, 0, X_1, X_2, X_3)
DFS(3, 0, X_1, X_2, X_3)
print(count)