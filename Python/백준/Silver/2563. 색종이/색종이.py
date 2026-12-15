a = [[0] * 100 for _ in range(100)]
b = 0

n = int(input())

for i in range(n):
	r, c = map(int, input().split())
	for j in range(10):
		for k in range(10):
			a[r+j][c+k] = 1

for i in range(100):
	for j in range(100):
		if a[i][j] == 1:
			b += 1

print(b)