n = int(input())
arr = []

for i in range(n):
	arr.append(input())

arr = sorted(set(arr), key = lambda s: (len(s), s))

for i in arr:
	print(i)