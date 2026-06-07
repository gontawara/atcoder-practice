import heapq

X = int(input())
Q = int(input())

small = []
large = []
heapq.heappush(small, -X)
for _ in range(Q):
    query = list(map(int, input().split()))
    for i in query:
        heapq.heappush(small, -i)
        heapq.heappush(large, -heapq.heappop(small))
        if len(small) < len(large):
            heapq.heappush(small, -heapq.heappop(large))
    print(-small[0])


    


    


