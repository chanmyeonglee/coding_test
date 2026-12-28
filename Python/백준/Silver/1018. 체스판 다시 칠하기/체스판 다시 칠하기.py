n, m = map(int, input().split())
arr = []

for i in range(n):
	a = input()
	arr.append(a)

min_v = 100

for i in range(n-7):
	for j in range(m-7):
		count = 0
		for k in range(8):
			for l in range(8):
				if (i+k+j+l) % 2 == 0 and  arr[i+k][j+l] == 'W':
					count += 1
				elif (i+k+j+l) % 2 == 1 and  arr[i+k][j+l] == 'B':
					count += 1
		min_v = min(min_v, count, 64-count)

print(min_v)