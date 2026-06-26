def calculate_bonus (sum_prodazhi, bonus_rate, min_bonus=1500):
    bonus = sum_prodazhi * bonus_rate
    if bonus<min_bonus:
        return min_bonus
    else:
        return bonus


employee_1 = calculate_bonus(50000,0.05)
print(employee_1)
employee_2 = calculate_bonus(10000,0.05, 3000)
print(employee_2)