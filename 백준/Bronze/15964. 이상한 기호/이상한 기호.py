import sys
input = sys.stdin.readline
print = sys.stdout.write

A,B = map(int, input().split())
print(f"{(A+B)*(A-B)}\n")