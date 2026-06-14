
import json
import os

from model.product import Product

class ProductRepository:
    def __init__(self, storage_file="products.json"):
        self.storage_file = storage_file
        self.products = []
        self.load_products()

    def load_products(self):
        if not os.path.exists(self.storage_file):
            return

        try:
            with open(self.storage_file, "r", encoding="utf-8") as file:
                data = json.load(file)
        except (json.JSONDecodeError, OSError):
            return

        for item in data:
            self.products.append(Product(item["id"], item["name"], item["price"]))

    def save_products(self):
        data = [
            {
                "id": product.get_id,
                "name": product.get_name,
                "price": product.get_price,
            }
            for product in self.products
        ]

        with open(self.storage_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

    def get_product(self):
        return self.products

    def get_next_id(self):
        if not self.products:
            return 1

        return max(product.get_id for product in self.products) + 1
    
    def add_product(self, product):
        self.products.append(product)
        self.save_products()

    def update_product(self, id, name, price):
        for product in self.products:
            if product.get_id == id:
                product.set_name = name
                product.set_price = price
                self.save_products()
                return True
        return False

    def remove_product(self, id):
        for product in self.products:
            if product.get_id == id:
                self.products.remove(product)
                self.save_products()
                return True
        return False
