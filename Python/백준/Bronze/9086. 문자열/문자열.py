n = int(input())

a = []
for i in range(n):
	a.append(input())

for i in range(n):
	print(f"{a[i][0]}{a[i][-1]}")