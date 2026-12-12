n , m = map(int, input().split())
arr = []

for i in range(1, n+1):
	arr.append(i)

for i in range(m):
	a, b = map(int, input().split())
	temp = arr[a-1]
	arr[a-1] = arr[b-1]
	arr[b-1] = temp

print(*arr)