from itertools import combinations, chain
from collections import defaultdict

N, K, M = map(int, input().split())
jewelries = list(list(map(int, input().split())) for _ in range(N))

jewelries_colors =set()
for jewelry in jewelries:
    jewelries_colors.add(jewelry[0])
colors_combinations = list(chain.from_iterable(combinations(jewelries_colors, r) for r in range(M, K+1)))

value_dict = defaultdict(list)
for jewelry in jewelries:
    value_dict[jewelry[0]].append(jewelry[1])
value_dict = {k: sorted(v, reverse=True) for k, v in value_dict.items()}

max_value = 0
for colors_combination in colors_combinations:
    value = 0
    for color in colors_combination:
        value += value_dict[color][0]
    max_value = max(max_value, value)
print(max_value)