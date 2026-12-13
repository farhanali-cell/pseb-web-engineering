# Day 02:
# Topic: conditional_statement
# Conditional statement wo hoti hn jin ko kisi condition k liay use krty hn mtlb jab hamian kisi kam ko check krna ho k agr ese ho to ye kro warna ye kro.


def get_ticket(age):

    if age < 18:
        return "Child"
    if age < 60:
        return "Normal"
    if age >= 60:
        return "Senior"

age = int(input("Please Enter your age: "))
print(get_ticket(age))

################ Dukaan ka bill ##################

def calculate_total(price , qty):
    return price * qty

total = calculate_total(150 , 3)

discounted_bill = total - 50

print("Total Bill: ",total)
print("Discounted Bill:",discounted_bill)

