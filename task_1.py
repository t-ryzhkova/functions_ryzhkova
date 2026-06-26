def calculate_net_profit (revenue, fixed_costs):
    profit = revenue - fixed_costs
    if profit<0:
        return 0
    tax = profit*0.18
    net_profit = profit - tax
    return net_profit

result_1 = calculate_net_profit(45000,15000)
print(result_1)

result_2 = calculate_net_profit(20000,25000)
print(result_2)