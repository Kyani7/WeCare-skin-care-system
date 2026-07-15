import datetime

def save_products(products):
    """
    Saves the product list to a file named 'products.txt'.

    Each product is written in the format:
    name, brand, stock, cost, country

    Args:
        products (list): A list of dictionaries, where each dictionary represents a product
        with keys 'name', 'brand', 'stock', 'cost', and 'country'.

    Returns:
        None

    Exceptions:
        Prints an error message if the file cannot be written.
    """
    try:
        with open("products.txt", "w") as file:
            for p in products:
                file.write(f"{p['name']}, {p['brand']}, {p['stock']}, {p['cost']}, {p['country']}\n")
    except Exception as e:
        print(f"Failed to save products: {e}")

def save_sale_invoice(customer, items, total):
    """
    Creates and saves a sale invoice for a customer.

    The invoice includes details of purchased items, VAT, and the grand total.

    Args:
        customer (str): The name of the customer.
        items (list): A list of dictionaries, where each dictionary represents an item
        with keys 'name', 'qty', 'free', 'subtotal', 'vat_amount', and 'total'.
        total (float): The grand total amount including VAT.

    Returns:
        None

    Exceptions:
        Prints an error message if the invoice cannot be saved.
    """
    try:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"sale_{customer}_{timestamp}.txt"
        with open(filename, "w") as f:
            f.write("WeCare - Customer Invoice\n")
            f.write(f"Date: {datetime.datetime.now()}\n")
            f.write(f"Customer: {customer}\n\n")
            f.write("Items Purchased:\n")
            for item in items:
                f.write(f"- {item['name']}: {item['qty']} (+{item['free']} free), Subtotal: Rs.{item['subtotal']:.2f}, VAT (13%): Rs.{item['vat_amount']:.2f}, Total: Rs.{item['total']:.2f}\n")
            f.write(f"\nGrand Total (with VAT): Rs.{total:.2f}\n")
        print(f"Invoice saved as {filename}")
    except Exception as e:
        print(f"Failed to save sale invoice: {e}")

def save_restock_invoice(supplier, items, total):
    """
    Creates and saves a restock invoice for a supplier.

    The invoice includes details of restocked items and the total cost.

    Args:
        supplier (str): The name of the supplier.
        items (list): A list of dictionaries, where each dictionary represents an item
        with keys 'name', 'qty', and 'cost'.
        total (float): The total cost of restocked items.

    Returns:
        None

    Exceptions:
        Prints an error message if the invoice cannot be saved.
    """
    try:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"restock_{supplier}_{timestamp}.txt"
        with open(filename, "w") as f:
            f.write("WeCare - Restock Invoice\n")
            f.write(f"Date: {datetime.datetime.now()}\n")
            f.write(f"Supplier: {supplier}\n\n")
            f.write("Items Restocked:\n")
            for item in items:
                line = f"- {item['name']}: {item['qty']} @ Rs.{item['cost']} = Rs.{item['qty'] * item['cost']}\n"
                f.write(line)
            f.write(f"\nTotal Cost: Rs.{total}\n")
        print(f"Invoice saved as {filename}")
    except Exception as e:
        print(f"Failed to save restock invoice: {e}")