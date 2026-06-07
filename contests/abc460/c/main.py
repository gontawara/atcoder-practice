import heapq
N, M = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

heapq.heapify(A)
heapq.heapify(B)

count = 0

while A and B:
    a = heapq.heappop(A)
    b = heapq.heappop(B)
    if b <= 2 * a:
        count += 1
    else:
        heapq.heappush(B, b)
print(count)
