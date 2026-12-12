n = int(input())
a = list(map(int, input().split()))
v = int(input())
c = 0

for j in a:
    if j == v:
        c += 1
print(c)