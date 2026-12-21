n = int(input())
m = int(input())
a = []

for i in range(n, m+1):
	if i == 1:
		continue
	is_prime = True
	for j in range(2, i // 2 + 1):
		if i % j == 0:
			is_prime = False
			break
	if is_prime:
		a.append(i)
if a:
	print(sum(a))
	print(min(a))
else:
	print(-1)