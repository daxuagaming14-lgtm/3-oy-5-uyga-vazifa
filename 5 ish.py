def find_product(**kwargs):
    return sum(1 for narx in kwargs.values() if narx > 100000)

print("5:", find_product(telefon=2000000, sichqoncha=80000, klaviatura=150000))
