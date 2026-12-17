s = input().upper()
a = []
c = [0] * 26

for i in range(65, 91):
	a.append(chr(i)) 

for i in range(len(s)):
	for j in range(len(a)):
		if s[i] == a[j]:
			c[j] += 1

if c.count(max(c)) > 1:
	print('?')
else:
	print(a[c.index(max(c))])