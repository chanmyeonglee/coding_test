n_1 = int(input())
arr_1 = set(map(int, input().split()))

n_2 = int(input())
arr_2 = list(map(int, input().split()))

for i in arr_2:
	if i in arr_1:
		print(1, end = ' ')
	else:
		print(0, end = ' ')