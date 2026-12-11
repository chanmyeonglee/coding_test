a, b = map(int, input().split())
c = int(input())

t = a*60 + b + c
if t >= 1440:
    t = t - 1440
print(t//60, t%60)

