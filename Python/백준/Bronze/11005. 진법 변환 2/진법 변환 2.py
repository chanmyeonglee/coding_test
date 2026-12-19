n, b = map(int, input().split())

num_list = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
a = ''

while n > 0:
	a += num_list[n % b]
	n //= b

print(a[::-1])