import sys
input = sys.stdin.readline
print = sys.stdout.write

N = int(input())
M = {
    "STRAWBERRY":0,
    "BANANA":0,
    "LIME":0,
    "PLUM":0
}

for _ in range(N):
    A,B = map(str, input().split())
    M[A] += int(B)

print(f"{'YES' if 5 in M.values() else 'NO'}\n")