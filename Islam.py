#Task 15.1
def area(width, height):
    return width * height

print(area(3, 4))
print(area(0, 5))


#15.2
def format_name(first, last):
    a = first.strip().title()
    b = last.strip().title()
    return f"{a} {b}"

name = format_name(" mia ", "LEE")
print(f"Hello, {name}!")


#Task 15.3
def final_price(price, percent=10):
    res = price - price * percent / 100
    return res

print(final_price(100))
print(final_price(100, 20))
print(final_price(100, percent=25))


#Task 15.4
def is_valid_score(score):
    return 0 <= score <= 100

print(is_valid_score(0))
print(is_valid_score(100))
print(is_valid_score(-1))
print(is_valid_score(101))


#15.5
def average(scores):
    if len(scores) == 0:
        return None
    res = sum(scores) / len(scores)
    return res

print(average([80, 100]))
print(average([]))


#15.6
def count_words(text):
    counts = {}
    words = text.lower().split()
    for i in words:
        if i in counts:
            counts[i] += 1
        else:
            counts[i] = 1
    return counts

a = count_words("Red red blue")
b = count_words("red")
print(a)
print(b)