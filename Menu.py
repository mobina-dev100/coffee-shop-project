# Menu.py

# منوی کافه در قالب دیکشنری (قیمت‌ها به تومان)
menu = {
    "coffee": 80000,
    "tea": 50000,
    "cake": 120000
}

def show_menu():
    print("\n--- Coffee Shop Menu ---")
    for item, price in menu.items():
        print(f"- {item.capitalize()}: {price} Tomans")
    print("------------------------")