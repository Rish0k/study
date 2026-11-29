#3
data = dict()
n = int(input())
for i in range(n):
    a = input().split()
    city, item, count = a[0], a[1], int(a[2])
    if city not in data:
        data[city] = {}
    data[city][item] = data[city].get(item, 0) + count
for city, items in data.items():
    counts = sum(items.values())
    print(city, counts)
