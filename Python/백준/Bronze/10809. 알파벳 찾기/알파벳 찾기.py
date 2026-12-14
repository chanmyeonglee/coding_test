s = input()
a = [0] * 26

for i in range(26):
	a[i] = s. find(chr(i+97))
	
print(*a)