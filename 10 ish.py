prices = [10000, 20000, 30000, 40000]
counts = [2, 3, 1, 4]
totals = list(map(lambda narx, soni: narx * soni, prices, counts))

print("10:", totals)
