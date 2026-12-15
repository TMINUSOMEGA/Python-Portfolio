#Online Store and Discount System Application of fundamental object-oriented programming principles in an e-commerce model.

class Product:
    def __init__(self, product_id, name, price, stock):
        self.product_id = product_id
        self.name = name
        self.__price = price
        self.__stock = stock

    @property
    def price(self):
        return self.__price

    @property
    def stock(self):
        return self.__stock

    def reduce_stock(self, quantity):
        if quantity <= 0 or quantity > self.__stock:
            raise ValueError(f"{self.name}: Wrong quantity. Available stock: {self.__stock}")
        self.__stock -= quantity 

class Discount:
    def __init__(self, description):
        self.description = description

    def apply(self, total_amount):
        raise NotImplementedError("Apply() method must be implemented in subclasses.")


class PercentageDiscount(Discount):
    def __init__(self, percentage):
        super().__init__(f"{percentage}% discount")
        self.percentage = percentage

    def apply(self, total):
        return total * (1 - self.percentage / 100)

class FixedAmountDiscount(Discount):
    def __init__(self, amount):
        super().__init__(f"{amount} Dram discount")
        self.amount = amount

    def apply(self, total):
        return max(0, total - self.amount)

class TieredDiscount(Discount):
    def __init__(self, threshold, percent):
        super().__init__(f"{percent}% discount  for purchases over {threshold} Dram")
        self.threshold, self.percent = threshold, percent

    def apply(self, total):
        return total * (1 - self.percent / 100) if total > self.threshold else total


class ShoppingCart:
    def __init__(self):
        self.__items = {}

    def add_item(self, product, quantity):
        product.reduce_stock(quantity)
        self.__items[product] = self.__items.get(product, 0) + quantity

    def calculate_total(self, discount=None):
        total = sum(p.price * q for p, q in self.__items.items())
        return discount.apply(total) if discount else total

#----------------------------------Cart Test---------------------------------------------

laptop = Product(1, "Laptop", 400000, 5)
mouse = Product(2, "Mouse", 8000, 10)

cart = ShoppingCart()

cart.add_item(laptop, 1)
cart.add_item(mouse, 2)
print(laptop.stock, mouse.stock)


try:
    cart.add_item(laptop, 10)
except ValueError as e:
    print("Wrong", e)

print(cart.calculate_total())
print(cart.calculate_total(PercentageDiscount(10)))