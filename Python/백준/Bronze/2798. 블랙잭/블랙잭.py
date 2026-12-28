n, m = map(int, input().split())

a = list(map(int, input().split()))

max_v = float('-inf')

for i in range(n-2):
	for j in range(i+1, n-1):
		for k in range(j+1, n):
			s = a[i] + a[j] + a[k]
			if s <= m and max_v < s:
				max_v = s

print(max_v)