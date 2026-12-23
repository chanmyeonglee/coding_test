n = int(input())
x = []
y = []

for i in range(n):
	a, b = map(int, input().split())
	x.append(a)
	y.append(b)

print(f"{(max(x) - min(x))* (max(y)-min(y))}")