s = input()
a = []
b = [3] *3 + [4] *3 + [5]*3 + [6]*3 + [7]*3 + [8]*4 + [9]*3 + [10]*4 
c = 0

for i in range(65, 91):
    a.append(chr(i))

for i in range(len(s)):
    k = a.index(s[i])
    c += b[k]

print(c)