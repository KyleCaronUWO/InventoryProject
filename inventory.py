class Product:
    def __init__(self, name, price, quantity):
        """Initialize product attributes."""
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        """Display the product's name, price, and current stock."""
        print(f"Product Name: {self.name}")
        print(f"Price per Unit: ${self.price:.2f}")
        print(f"Quantity in Stock: {self.quantity}")

    def update_quantity(self, amount):
        """
        Update the quantity. 
        Positive numbers for restocking, negative for sales.
        """
        if self.quantity + amount < 0:
            print(f"Error: Cannot sell {abs(amount)} units. Only {self.quantity} available.")
        else:
            self.quantity += amount
            action = "restocked" if amount > 0 else "sold"
            print(f"Successfully {action} {self.name}. New quantity: {self.quantity}")

    def get_value(self):
        """Calculate the total value for this specific product."""
        return self.price * self.quantity


def main():
    # 1. Initialize the inventory (list of products)
    inventory = []

    print("--- Store Inventory System ---")

    # 2. Allow users to add new products (represented by adding to the list)
    inventory.append(Product("Laptop", 1200.00, 5))
    inventory.append(Product("Smartphone", 800.00, 10))
    inventory.append(Product("Headphones", 150.00, 20))
    
    print(f"Inventory initialized with {len(inventory)} products.\n")

    # 3. Scenario Interaction
    
    # Display initial info
    print("--- Current Inventory Status ---")
    for item in inventory:
        item.display_info()
        print("-" * 20)

    # 4. Updating quantities (Sales and Restocking)
    print("\n--- Processing Transactions ---")
    
    # Selling 2 Laptops (Negative number)
    inventory[0].update_quantity(-2)
    
    # Restocking 10 Headphones (Positive number)
    inventory[2].update_quantity(10)
    
    # Attempting to sell more than available (Error handling)
    inventory[1].update_quantity(-15)

    # 5. Calculate and display total inventory value
    total_inventory_value = sum(item.get_value() for item in inventory)

    print("\n--- Final Inventory Summary ---")
    for item in inventory:
        print(f"{item.name}: {item.quantity} units @ ${item.price:.2f} each")

    print(f"\nTotal Value of All Inventory: ${total_inventory_value:,.2f}")

if __name__ == "__main__":
    main()