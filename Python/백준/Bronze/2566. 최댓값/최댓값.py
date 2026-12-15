a = []
m = -1
r = 0
c = 0

for i in range(9):
	a.append(list(map(int, input().split())))

for i in range(9):
	k = max(a[i])
	if k > m:
		m = k
		r = i + 1
		c = a[i].index(k) + 1

print(m)
print(r, c)