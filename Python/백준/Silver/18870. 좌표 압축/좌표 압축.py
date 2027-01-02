n = int(input())
arr = list(map(int, input().split()))

a = sorted(set(arr))

dic = {}

for i, v in enumerate(a):
	dic[v] = i

for i in arr:
	print(dic[i], end = ' ')