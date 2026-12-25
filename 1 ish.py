def sum_even(*args):
    return sum(son for son in args if son % 2 == 0)

print("1:", sum_even(1, 2, 3, 4, 5, 6))
