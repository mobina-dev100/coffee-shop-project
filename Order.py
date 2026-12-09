# Order.py
from Menu import menu

def add_order(orders_list):
    item_name = input("Enter product name: ").lower()
    
    # بررسی اینکه آیا محصول در منو وجود دارد یا خیر
    if item_name in menu:
        try:
            quantity = int(input("Enter quantity: "))
            if quantity <= 0:
                print("Quantity must be greater than zero.")
                return
                
            # ذخیره سفارش در لیست به صورت یک دیکشنری
            order = {
                "name": item_name,
                "price": menu[item_name],
                "quantity": quantity
            }
            orders_list.append(order)
            print(f"'{item_name}' added to orders.")
            
        except ValueError:
            print("Invalid input. Quantity must be a number.")
    else:
        print("Sorry, this item is not on the menu.")

def show_orders(orders_list):
    print("\n--- Current Orders ---")
    if not orders_list:
        print("No orders have been placed yet.")
        return
        
    for i, order in enumerate(orders_list, 1):
        print(f"{i}. {order['name'].capitalize()} - Price: {order['price']} - Qty: {order['quantity']}")