import sys
input = sys.stdin.readline
print = sys.stdout.write

s = input().rstrip()

for i in s:
    print(f"{i.lower() if i.isupper() else i.upper()}")