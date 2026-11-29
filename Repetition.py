n = int(input())
unic_n = []
for i in range(n):
    a = input().split()
    b = f"{a[0]}{a[1]}"
    unic_n.append(b)
unic_n = list(set(unic_n))
sorted_unic_n = sorted(unic_n)
a = []
for i in sorted_unic_n:
    a.append((int(i[0]), int(i[1])))
print(a)
print(len(a))

