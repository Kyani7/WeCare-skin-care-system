import read
import write
import operation
# Main loop for the WeCare system
def main():
    """
    Main loop for the WeCare Skin Care System.
    
    This function provides a menu-driven interface for managing products, selling products,
    restocking inventory, adding new products, and exiting the system. It handles user input
    and calls appropriate functions from the `read`, `write`, and `operation` modules.
    
    Menu Options:
    1. Display Products: Displays the current inventory.
    2. Sell Products: Processes a sale, generates an invoice, and updates inventory.
    3. Restock Products: Processes restocking, generates a restock invoice, and updates inventory.
    4. Add New Product: Adds a new product to the inventory.
    5. Exit: Exits the system.
    
    Exceptions are handled gracefully, and error messages are displayed for any issues.
    """
    try:
        products = read.read_products() # Load products first
    except Exception as e:
        print(f"Error loading products: {e}")
        return
    while True:
        print("\nWeCare Skin Care System")
        print("1. Display Products")
        print("2. Sell Products")
        print("3. Restock Products")
        print("4. Add New Product")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            try:
                if not products:
                    print("\nInventory is empty!")
                else:
                    operation.display_inventory(products) # Show inventory
            except Exception as e:
                print(f"Error displaying inventory: {e}")
        elif choice == "2":
            try:
                if not products:
                    print("\nNo products available to sell!")
                else:
                    items, total, customer = operation.sell_products(products)
                    if items:
                        write.save_sale_invoice(customer, items, total)
                        print(f"\nSale Summary for {customer}:")
                        for item in items:
                            print(f"{item['name']}: {item['qty']} units (+{item['free']} free), Subtotal: Rs.{item['subtotal']:.2f}, VAT (13%): Rs.{item['vat_amount']:.2f}, Total: Rs.{item['total']:.2f}")
                        print(f"Grand Total (with VAT): Rs.{total:.2f}")
                    write.save_products(products)
            except Exception as e:
                print(f"Error during sale: {e}")
        elif choice == "3":
            try:
                if not products:
                    print("\nNo products available to restock!")
                else:
                    items, total, supplier = operation.restock_products(products)
                    if items:
                        write.save_restock_invoice(supplier, items, total)
                        print(f"\nRestock Summary for {supplier}:")
                        for item in items:
                            print(f"{item['name']}: {item['qty']} units at Rs.{item['cost']} each")
                        print(f"Total Cost: Rs.{total:.2f}")
                    write.save_products(products)
            except Exception as e:
                print(f"Error during restock: {e}")
        elif choice == "4":
            try:
                operation.add_product(products)
                write.save_products(products)
            except Exception as e:
                print(f"Error adding new product: {e}")

        elif choice == "5":
            print("Thank you for using WeCare System!")
            break
        else:
            print("Invalid choice! Please select 1-5.")

if __name__ == "__main__":
    main()
