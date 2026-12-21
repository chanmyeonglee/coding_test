n = int(input())

while n != -1:
	a = []
	for i in range(1, n//2+1):
		if n % i == 0:
			a.append(i)
	if sum(a) == n:
		print(f"{n} = 1", end =" ")
		for i in range(1, len(a)):		
			print(f"+ {a[i]}", end = " ")
		print()
	else:
		print(f"{n} is NOT perfect.")
	n = int(input())