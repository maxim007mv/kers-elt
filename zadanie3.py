
s = list(map(int, input().split()))
l = float('inf')
k = 0

for s in s:
    if s < l:
        l = s
    else:
        k = max(k, s - l)

print(k)
