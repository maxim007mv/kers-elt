def isValid(s):
    l = []
    for k in s:
        if k in '([{':
            l.append(k)
        else:
            if not l:
                return False
            if (k == ')' and l[-1] != '(') or (k == ']' and l[-1] != '[') or (k == '}' and l[-1] != '{'):
                return False
            l.pop()
    return not l



s = input().strip()
print('true' if isValid(s) else 'false')

