import sys
input = sys.stdin.readline
print = sys.stdout.write

n, t, m = map(int, input().split())
s, e = map(int, input().split())
INF = 10e8

L1 = [[INF for _ in range(n)] for _ in range(t+1)]
L1[0][s] = 0
for i in range(t):
    L1[i+1][:] = L1[i][:]
    for _ in range(m):
        a, b, c = map(int, input().split())
        L1[i+1][b] = min(L1[i+1][b], L1[i][a]+c)
        L1[i+1][a] = min(L1[i+1][a], L1[i][b]+c)

print(f"{L1[-1][e] if L1[-1][e] < INF else -1}")