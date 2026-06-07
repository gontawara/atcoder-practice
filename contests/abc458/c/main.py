S = input()
indexes = [i for i, c in enumerate(S) if c == 'C']
count = 0
for i in indexes:
    count += min(len(S) - i, i+1)
print(count)