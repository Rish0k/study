#2
lst_1 = list(map(int, input().split()))
lst_2 = list(map(int, input().split()))
print([x for x in sorted(set(lst_1) - set(lst_2)) if x % 2 == 0])
print([x for x in sorted(set(lst_1) ^ set(lst_2))])