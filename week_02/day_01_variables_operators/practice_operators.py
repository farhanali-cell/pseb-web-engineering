# Week 02 - Day 01
# Topic: Operators
# Maine kya seekha: operators ki madad se hisaab kitaab karte hain,
# aur strings ko bhi + aur * se jor ya dohra sakte hain.

a = 17
b = 5

addition = a + b
subtraction = a - b
multiplication = a * b
division = a / b            # hamesha point wala nateeja
floor_division = a // b     # sirf poora hissa
remainder = a % b           # baqi bacha hua
power = a ** b              # a ki power b

print(f"{a} + {b} = {addition}")
print(f"{a} - {b} = {subtraction}")
print(f"{a} * {b} = {multiplication}")
print(f"{a} / {b} = {division}")
print(f"{a} // {b} = {floor_division}")
print(f"{a} % {b} = {remainder}")
print(f"{a} ** {b} = {power}")

# Strings ke saath operators
first_str = "Farhan"
second_str = "Ali"

print(first_str + " " + second_str)   # jorna, beech mein space
print((first_str + " ") * 5)          # dohrana