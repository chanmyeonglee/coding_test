n, m = map(int, input().split())
b = [0]*(n+1)

for i in range(m):
	a = list(map(int, input().split()))
	for j in range(a[0], a[1]+1):
		b[j] = a[2]

for i in range(1, n+1):
	print(b[i])