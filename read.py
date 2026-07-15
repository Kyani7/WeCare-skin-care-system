# Reads products from file, skips bad lines
def read_products():
    """
    Reads product data from the 'products.txt' file and returns a list of products.

    Each line in the file should contain product details in the format:
    name, brand, stock, cost, country

    Malformed lines or lines with invalid data are skipped, and appropriate error
    messages are displayed.

    Returns:
        list: A list of dictionaries, where each dictionary represents a product
        with keys 'name', 'brand', 'stock', 'cost', and 'country'.

    Raises:
        FileNotFoundError: If the 'products.txt' file is not found.
        Exception: For any other unexpected errors during file reading.
    """
    products = []
    try:
        with open("products.txt", "r") as file:
            for line in file:
                if line.strip():
                    parts = line.strip().split(", ")
                    if len(parts) != 5:
                        print(f"Skipping malformed line: {line.strip()}")
                        continue
                    try:
                        products.append({
                            "name": parts[0],
                            "brand": parts[1],
                            "stock": int(parts[2]),
                            "cost": int(parts[3]),
                            "country": parts[4]
                        })
                    except ValueError:
                        print(f"Invalid stock or cost format in line: {line.strip()}")
        return products
    except FileNotFoundError:
        print("Error: 'products.txt' file not found!")
        exit()
    except Exception as e:
        print(f"Unexpected error while reading products: {e}")
        exit()