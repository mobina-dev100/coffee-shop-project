# Main.py
import Menu
import Order
import Billing

def main():
    # لیست خالی برای نگهداری سفارش‌ها در طول اجرای برنامه
    orders = []

    while True:
        print("\n========== Coffee Shop ==========")
        print("1. Show Menu")
        print("2. Add Order")
        print("3. Show Orders")
        print("4. Calculate Total")
        print("5. Print Invoice")
        print("6. Exit")
        print("=================================")
        
        choice = input("Your choice: ")

        if choice == '1':
            Menu.show_menu()
        elif choice == '2':
            Order.add_order(orders)
        elif choice == '3':
            Order.show_orders(orders)
        elif choice == '4':
            total = Billing.calculate_total(orders)
            print(f"\nTotal amount of current orders: {total} Tomans")
        elif choice == '5':
            Billing.print_invoice(orders)
        elif choice == '6':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()