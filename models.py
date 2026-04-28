class Part:
    def __init__(self, name, category, price, quantity):
        self.name = name
        self.category = category
        self.price = float(price)
        self.quantity = int(quantity)

    def update_stock(self, amount):
        self.quantity += amount
        return f"Stock updated for {self.name}."

    def get_total_value(self):
        return self.price * self.quantity

    def display_info(self):
        return f"Part: {self.name:25} | Cat: {self.category:15} | Price: {self.price:>8.2f} eu. | Stock: {self.quantity}"