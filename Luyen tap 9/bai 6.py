class Product:
    def __init__(self, price):
        self._price = price

    def get_price(self):
        return self._price

    def set_price(self, value):
        if value > 0:
            self._price = value
        else:
            print("Giá phải > 0")

    price = property(get_price, set_price)

    def __str__(self):
        return f"Giá sản phẩm: {self._price}"

p = Product(100)
print(p)
p.price = 200
print(p)