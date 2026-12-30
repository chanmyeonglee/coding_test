n = input()
n = sorted(n)

for i in range(1, len(n)+1):
	print(int(n[-i]), end = '')