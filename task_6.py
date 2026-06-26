base_discount = 0.05

def calculate_basic_customer (amount):
    discount = base_discount*amount
    amount -= discount
    return amount

def calculate_vip_customer (amount):
    vip_discount = 0.2
    discount = vip_discount*amount
    amount -= discount
    return amount

vip_result = calculate_vip_customer(5000)
print(vip_result)

basic_customer = calculate_basic_customer(5000)
print(basic_customer)
