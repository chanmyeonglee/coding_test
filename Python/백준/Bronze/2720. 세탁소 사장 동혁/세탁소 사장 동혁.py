t = int(input())

for i in range(t):
	c = int(input())
	s = []
	s.append(c // 25)
	c %= 25
	s.append(c // 10)
	c %= 10
	s.append(c // 5)
	c %= 5
	s.append(c // 1)
	print(*s)