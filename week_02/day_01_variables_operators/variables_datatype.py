# Week 02 - Day 01
# Topic: Variables aur data types
# Maine kya seekha: variable ek box hai jis mein data rakhte hain,
# aur har data ki apni qism (type) hoti hai.

# str   : text, quotes " " mein likhte hain, jaise "Ali"
# int   : poora number, jaise 21
# float : point wala number, jaise 5.6
# bool  : sirf True ya False (pehla harf bara likhna zaroori hai)

name = "Farhan Ali"
age = 21
height = 5.6
is_student = True

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))

print(
    f"My Name is: {name} - {type(name)} age: {age} - {type(age)} height: {height} - {type(height)} and is_student: {is_student} - {type(is_student)}"
)
