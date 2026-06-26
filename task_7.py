transactions_uah = [1200, 450, 890, 15000, 320, 50]
transactions_usd = list(map(lambda x: round(x/44, 2), transactions_uah))
print(*transactions_usd)