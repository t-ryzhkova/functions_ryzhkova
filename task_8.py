transfers = [50, 1500, 3200, 15, 25000, 400, 31000]
sus = list(filter(lambda x: x<=100 or x>=20000,transfers))
print(*sus)
