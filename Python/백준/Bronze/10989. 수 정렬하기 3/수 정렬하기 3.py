import sys

input = sys.stdin.readline
n = int(input())

count = [0] * 10001
for _ in range(n):
    count[int(input())] += 1

write = sys.stdout.write
for i in range(1, 10001):
    c = count[i]
    if c:
        line = f"{i}\n"
        for _ in range(c):
            write(line)
