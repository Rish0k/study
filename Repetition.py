#1
def f(x):
    while '!' in x or ',' in x:
        if '!' in x:
            x = x.replace('!', '')
        if ',' in x:
                    x = x.replace(',', '')
    return x


string = input()
split_str = string.split()
for i in range(len(split_str)):
      split_str[i] = f(split_str[i])
lenlst = len(split_str)
result = '_'.join(split_str)
print(result, lenlst)
