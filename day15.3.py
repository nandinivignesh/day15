class Product:
    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

class ShoppingCart:
    def __init__(self):
        self.items = {}  # {product_id: quantity}

    def add_item(self, product_id, quantity, product_catalog):
        if product_id not in product_catalog:
            raise ValueError("Error: Product not found.")
        product = product_catalog[product_id]
        if product.stock < quantity:
            raise ValueError(f"Error: Insufficient stock for {product.name}. Only {product.stock} remaining.")
        self.items[product_id] = self.items.get(product_id, 0) + quantity
        print(f"Added {quantity} of {product.name} to cart.")

    def remove_item(self, product_id, quantity=None):
        if product_id not in self.items:
            raise ValueError("Error: Item not in cart.")
        if quantity is None or quantity >= self.items[product_id]:
            del self.items[product_id]
            print(f"Removed all of product ID {product_id} from cart.")
        else:
            self.items[product_id] -= quantity
            print(f"Removed {quantity} of product ID {product_id} from cart.")

    def calculate_total(self, product_catalog):
        total = 0
        for product_id, quantity in self.items.items():
            product = product_catalog[product_id]
            total += product.price * quantity
        return total

    def checkout(self, product_catalog, payment_amount):
        calculated_total = self.calculate_total(product_catalog)
        if payment_amount != calculated_total:
            raise ValueError("Error: Invalid payment amount. Please ensure the payment matches your order total.")
        
        # Simulate payment processing and stock update
        for product_id, quantity in self.items.items():
            product_catalog[product_id].stock -= quantity
        self.items = {} # Clear cart after successful checkout
        print("Checkout successful!")

# Example Usage
product_catalog = {
    "P001": Product("P001", "Laptop", 1200.00, 5),
    "P002": Product("P002", "Mouse", 25.00, 10),
}

cart = ShoppingCart()

try:
    cart.add_item("P001", 2, product_catalog)
    cart.add_item("P002", 1, product_catalog)
    # Attempt to add non-existent product
    # cart.add_item("P003", 1, product_catalog) 
    # Attempt to add more than available stock
    # cart.add_item("P001", 6, product_catalog) 
    
    print(f"Cart total: ${cart.calculate_total(product_catalog):.2f}")
    
    # Simulate checkout
    cart.checkout(product_catalog, 2425.00) # Correct payment
    # cart.checkout(product_catalog, 2400.00) # Invalid payment
except ValueError as e:
    print(e)