a = []
for i in range(9):
    a.append(int(input()))

print(max(a))
        
for j in range(9):
    if a[j] == max(a):
        print(j+1)
        break