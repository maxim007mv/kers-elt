
s = list(map(int, input().split()))
l = list(map(int, input().split()))
k = list(map(int, input().split()))


k = [k[0] - 1, k[1] - 1, k[0] + k[1] - 1]

while k[1] >= 0:
    if k[0] >= 0 and s[k[0]] > l[k[1]]:
        s[k[2]] = s[k[0]]
        k[0] -= 1
    else:
        s[k[2]] = l[k[1]]
        k[1] -= 1
    k[2] -= 1

print(s)
