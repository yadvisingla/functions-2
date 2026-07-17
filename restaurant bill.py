def total_price (bill_a, tip_a):
    tip = tip_a / 100 * bill_a
    total = bill_a + tip
    return total
print(total_price(1000, 20))
print(f"Total price is : ${total_price(300, 10):.2f}")
