a = []
b = []
for i in range(10):
	a.append(int(input()))

for i in a:
	if (i % 42) not in b:
		b.append(i % 42)

print(len(b))