import sys
input = sys.stdin.readline
print = sys.stdout.write

T = int(input())

for _ in range(T):
    s = input().rstrip()
    n,m = 1,0

    l,r = 0, len(s)-1
    while l < r:
        if s[l] != s[r]:
            m = 0
            break
        else:
            l += 1
            r -= 1
            n += 1
    else:
        m = 1

    print(f"{m} {n}\n")