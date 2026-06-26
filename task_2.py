def calculate_credit(montly_profit, borgi):
    if montly_profit<=0:
        text = "Відмовлено: некореткний дохід"
        return text
    navantazhenya = (montly_profit/borgi)*100
    if navantazhenya>40:
        text = "відмовлено"
        return text
    else:
        text = "схвалено"
        return text

tolik_asks_for_credit = calculate_credit(40000, 18000)
print(tolik_asks_for_credit)

