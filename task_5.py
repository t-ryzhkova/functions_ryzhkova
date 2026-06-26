def calculate_bonus (*args):
    total = 0
    for i in args:
        if i < 10000:
            premiya = 0
        elif 10000<=i<=50000:
            premiya = i*0.05
            total += premiya
        else:
            premiya = i*0.1
            total += premiya
    return total
result = calculate_bonus(5000, 12000, 60000, 8000)
print(f"Загальна сума бонусів для даного менеджера: {result} грн")
