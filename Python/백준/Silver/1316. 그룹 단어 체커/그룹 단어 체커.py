n = int(input())
c = 0

for i in range(n):
	s = input()
	if list(s) == sorted(s, key = s.find):
		c += 1

print(c)