# Day 02:
# Topic: Functions
# Functions ak block of code hota hy aur is ko reuseable code khty hn q k ham is ko ak bar likh kr kahin bhi use kr sakty hn aur is ki madad sy code clean aur chota ho jata hy.


def add(a, b):
    return a + b


total = add(5, 8)
print(total)


def square(a):
    return a * a


print(f"Square of an number: {square(5)}")


def is_even(n):
    return n % 2 == 0


print(is_even(8))
