arr = []

for i in range(5):
	a = int(input())
	arr.append(a)

arr.sort()

s = 0

for i in arr:
	s += i

print(s//5)
print(arr[2])
