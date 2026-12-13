n, m = map(int, input().split())

a = [0]*n

for i in range(n):
	a[i] = i+1

for _ in range(m):
	i, j = map(int, input().split())
	for k in range((j-i)//2+1):
		a[i-1+k], a[j-1-k] = a[j-1-k], a[i-1+k]

print(*a)