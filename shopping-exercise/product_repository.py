import json
from pathlib import Path


class ProductRepository:
    """Persistência simples de produtos em um arquivo JSON."""

    def __init__(self, file_path="products.json"):
        self.file_path = Path(file_path)

    def _read(self):
        if not self.file_path.exists():
            return []
        with self.file_path.open(encoding="utf-8") as file:
            return json.load(file)

    def _write(self, products):
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(products, file, ensure_ascii=False, indent=2)

    def find_by_id(self, product_id):
        return next((p for p in self._read() if p["id"] == product_id), None)

    def list_all(self):
        return self._read()

    def add(self, product):
        products = self._read()
        if self.find_by_id(product["id"]):
            raise ValueError("Produto já cadastrado")
        self._validate(product)
        products.append(dict(product))
        self._write(products)
        return dict(product)

    def update(self, product_id, changes):
        products = self._read()
        for index, product in enumerate(products):
            if product["id"] == product_id:
                updated = {**product, **changes, "id": product_id}
                self._validate(updated)
                products[index] = updated
                self._write(products)
                return dict(updated)
        raise KeyError(f"Produto não encontrado: {product_id}")

    @staticmethod
    def _validate(product):
        required = {"id", "name", "price", "stock"}
        if not required.issubset(product) or not product["name"]:
            raise ValueError("Produto deve conter id, nome, preço e estoque")
        if product["price"] < 0 or product["stock"] < 0:
            raise ValueError("Preço e estoque não podem ser negativos")
