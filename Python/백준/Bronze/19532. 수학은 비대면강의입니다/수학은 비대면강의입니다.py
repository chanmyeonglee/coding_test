a, b, c, d, e, f = map(int, input().split())

def cal1(x, y):
	if a*x + b*y == c:
		if d*x+e*y == f:
			print(x, y)

for i in range(-999, 1000):
	for j in range(-999, 1000):
		cal1(i, j)