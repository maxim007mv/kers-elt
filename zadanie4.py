
s = input().strip()
l = input().strip()

if len(s) != len(l):
    print('false')
else:
    k = [0] * 26
    for s in s:
        k[ord(s) - 97] += 1
    for l in l:
        k[ord(l) - 97] -= 1
        if k[ord(l) - 97] < 0:
            print('false')
            break
    else:
        for l in k:
            if l != 0:
                print('false')
                break
        else:
            print('true')
