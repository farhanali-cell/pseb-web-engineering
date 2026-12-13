# Day 02
# Topic: Return vs Print
# Return: is ko ham is liay use krty hn ka agr hamian ak value chahie aur ham us ko kahin store krna chahin ya agy use krna chahin.
# Print: ye tab use hota hy jab hamian koi shy just show krwani ho leni na ho.


def full_price(price, qty):
    return price * qty

def apply_discount(total,percent):
    discount = total * percent / 100 
    return total - discount

def show_bill(total):
    print("Bill:", total)

total = full_price(200, 3)
final = apply_discount(total, 10)
show_bill(final)
