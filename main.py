class Part:
    def __init__(self, name, category, price, quantity):
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def display_info(self):
        return f"[{self.category}] {self.name:25} | Price: {self.price:>8.2f} | Stock: {self.quantity}"

    def get_total_value(self):
        return self.price * self.quantity

def main():
    inventory = [
        Part("Audi A5 Front Bumper", "Exterior", 850.00, 1),
        Part("VW Arteon LED Headlight", "Lighting", 1400.00, 6),
        Part("Audi A5 Brake Pads", "Brakes", 120.00, 10),
        Part("VW Arteon Hood", "Exterior", 950.00, 1),
        Part("Audi RS S-Line Wheel", "Wheels", 600.00, 4),
        Part("VW Tiguan dashboard", "Interior", 900.00, 3),
    ]

    print("=== AUTO PARTS INVENTORY SYSTEM ===")
    print("-" * 70)

    for item in inventory:
        print(item.display_info())

    print("\n>>> RESTOCK ALERT (Stock < 2):")
    for item in inventory:
        if item.quantity < 2:
            print(f"CRITICAL: {item.name} needs restocking!")

    total_value = sum(item.get_total_value() for item in inventory)
    
    print("-" * 70)
    print(f"TOTAL WAREHOUSE VALUE: {total_value:.2f} EU")
    print("-" * 70)

if __name__ == "__main__":
    main()