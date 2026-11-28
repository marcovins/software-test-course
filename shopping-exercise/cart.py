class ShoppingCart:
    def __init__(self, product_repository):
        self.product_repository = product_repository
        self.items = []

    def add_product(self, product_id, quantity=1):
        if quantity <= 0:
            raise ValueError("Quantidade deve ser positiva")
        product = self.product_repository.find_by_id(product_id)
        if product is None:
            raise KeyError(f"Produto não encontrado: {product_id}")
        already_added = sum(item["quantity"] for item in self.items if item["product_id"] == product_id)
        if already_added + quantity > product["stock"]:
            raise ValueError("Estoque insuficiente")
        self.items.append({"product_id": product_id, "quantity": quantity, "unit_price": product["price"]})

    def subtotal(self):
        return sum(item["quantity"] * item["unit_price"] for item in self.items)

    def clear(self):
        self.items.clear()
