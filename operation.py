# Shows inventory in a clean table
def display_inventory(products):
    """
    Displays the current inventory in a tabular format.

    Args:
        products (list): A list of dictionaries, where each dictionary represents a product
        with keys such as 'name', 'brand', 'stock', 'cost', and 'country'.

    Returns:
        None
    """
    print("\nCurrent Inventory:")
    print(f"{'No.':<4} {'Product Name':<20} {'Brand':<15} {'Stock':<6} {'Price':<8} {'Country':<12}")
    print("-" * 75)
    for idx, p in enumerate(products, 1):
        print(f"{idx:<4} {p['name']:<20} {p['brand']:<15} {p['stock']:<6} Rs.{p['cost']*2:<7} {p['country']:<12}")

# Handles product sales with VAT and free items
def sell_products(products):
    """
    Handles the sale of products, calculates VAT, and manages free items.

    Args:
        products (list): A list of dictionaries, where each dictionary represents a product
        with keys such as 'name', 'brand', 'stock', and 'cost'.

    Returns:
        tuple: A tuple containing:
            - items (list): A list of sold items with details like quantity, subtotal, VAT, and total.
            - grand_total (float): The total amount including VAT for all sold items.
            - customer (str): The name of the customer.
    """
    customer = input("Customer name: ").strip()
    items = []
    grand_total = 0
    VAT_RATE = 0.13  # 13% VAT
    while True:
        display_inventory(products)
        selection = input("Enter product name (or 'done' to finish): ").strip()
        if selection.lower() == 'done':
            break
        product = next((p for p in products if p['name'].lower() == selection.lower()), None)
        if not product:
            print("Product not found! Please enter a valid product name.")
            continue
        while True:
            try:
                qty_input = input(f"Quantity for {product['name']} (or 'back' to select another product): ").strip()
                if qty_input.lower() == 'back':
                    break
                qty = int(qty_input)
                if qty < 1:
                    print("Minimum quantity is 1")
                    continue
                free = qty // 3
                total_qty = qty + free
                if product['stock'] < total_qty:
                    print(f"Not enough stock! Available: {product['stock']}")
                    break
                product['stock'] -= total_qty
                subtotal = qty * (product['cost'] * 2)
                vat_amount = subtotal * VAT_RATE
                item_total = subtotal + vat_amount
                grand_total += item_total
                items.append({
                    'name': product['name'],
                    'qty': qty,
                    'free': free,
                    'subtotal': subtotal,
                    'vat_amount': vat_amount,
                    'total': item_total
                })
                print(f"Added {qty} {product['name']} (+{free} free), Subtotal: Rs.{subtotal:.2f}, VAT (13%): Rs.{vat_amount:.2f}, Total: Rs.{item_total:.2f}")
                break
            except ValueError:
                print("Invalid input! Please enter a valid number or 'back'.")
    return items, grand_total, customer

# Manages restocking with cost updates
def restock_products(products):
    """
    Handles the restocking of products and updates their cost if necessary.

    Args:
        products (list): A list of dictionaries, where each dictionary represents a product
        with keys such as 'name', 'brand', 'stock', and 'cost'.

    Returns:
        tuple: A tuple containing:
            - items (list): A list of restocked items with details like quantity and cost.
            - total (float): The total cost of restocked items.
            - supplier (str): The name of the supplier.
    """
    supplier = input("Supplier name: ").strip()
    items = []
    while True:
        display_inventory(products)
        selection = input("Enter product name (or 'done' to finish): ").strip()
        if selection.lower() == 'done':
            break
        product = next((p for p in products if p['name'].lower() == selection.lower()), None)
        if not product:
            print("Product not found! Please enter a valid product name.")
            continue
        while True:
            try:
                qty_input = input(f"Restock quantity for {product['name']} (or 'back' to select another product): ").strip()
                if qty_input.lower() == 'back':
                    break
                qty = int(qty_input)
                if qty < 1:
                    print("Minimum quantity is 1")
                    continue
                new_cost = input(f"New cost price (current: Rs.{product['cost']}) [Enter to keep]: ").strip()
                if new_cost:
                    try:
                        product['cost'] = int(new_cost)
                    except ValueError:
                        print("Invalid input! Cost price not updated.")
                product['stock'] += qty
                items.append({'name': product['name'], 'qty': qty, 'cost': product['cost']})
                print(f"Restocked {qty} of {product['name']}")
                break
            except ValueError:
                print("Invalid input! Please enter a valid number or 'back'.")
    total = sum(item['qty'] * item['cost'] for item in items)
    return items, total, supplier

# Adds a new product with validation
def add_product(products):
    """
    Adds a new product to the inventory with validation for input fields.

    Args:
        products (list): A list of dictionaries, where each dictionary represents a product.

    Returns:
        dict: The newly added product as a dictionary, or None if the operation is canceled.
    """
    print("\nAdd New Product")
    while True:
        name = input("Product name (or 'cancel' to exit): ").strip()
        if name.lower() == 'cancel':
            return None
        if not name:
            print("Product name cannot be empty!")
            continue
        if any(p['name'].lower() == name.lower() for p in products):
            print("Product name already exists! Please choose a different name.")
            continue
        brand = input("Brand: ").strip()
        if not brand:
            print("Brand cannot be empty!")
            continue
        while True:
            try:
                stock = int(input("Initial stock quantity: ").strip())
                if stock < 0:
                    print("Stock quantity cannot be negative!")
                    continue
                break
            except ValueError:
                print("Invalid input! Please enter a valid number.")
        while True:
            try:
                cost = int(input("Cost price (Rs.): ").strip())
                if cost < 0:
                    print("Cost price cannot be negative!")
                    continue
                break
            except ValueError:
                print("Invalid input! Please enter a valid number.")
        country = input("Country of origin: ").strip()
        if not country:
            print("Country cannot be empty!")
            continue
        new_product = {
            'name': name,
            'brand': brand,
            'stock': stock,
            'cost': cost,
            'country': country
        }
        products.append(new_product)
        print(f"Added new product: {name} ({brand}, {stock} units, Rs.{cost}, {country})")
        return new_product

