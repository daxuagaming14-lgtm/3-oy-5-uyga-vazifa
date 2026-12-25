def min_positive(*args):
    return min((son for son in args if son > 0), default=None)

print("3:", min_positive(-5, 8, 0, 3, 12))
