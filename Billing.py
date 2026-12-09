# Billing.py

def calculate_total(orders_list):
    total = 0
    for order in orders_list:
        total += order['price'] * order['quantity']
    return total

def calculate_discount(total_amount):
    # اگر مبلغ بیشتر از یک میلیون تومان بود، ۱۰ درصد تخفیف
    if total_amount > 1000000:
        return total_amount * 0.10
    else:
        return 0

def print_invoice(orders_list):
    if not orders_list:
        print("\nNo orders to print an invoice for.")
        return

    print("\n========== FINAL INVOICE ==========")
    for order in orders_list:
        item_total = order['price'] * order['quantity']
        print(f"{order['name'].capitalize()} (x{order['quantity']}): {item_total} Tomans")
    
    print("-" * 35)
    
    total = calculate_total(orders_list)
    discount = calculate_discount(total)
    final_payment = total - discount
    
    print(f"Total Amount: {total} Tomans")
    print(f"Discount: {discount} Tomans")
    print(f"Final Payment: {final_payment} Tomans")
    print("===================================")