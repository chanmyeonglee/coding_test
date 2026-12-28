n = int(input())
s = 0

for i in range(1, n):
	i = str(i)
	if int(i) + sum(map(int, i)) == n:
		s = i
		break

print(s)