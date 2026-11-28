import json
import pytest

from product_repository import ProductRepository


def test_consulta_cadastro_e_atualizacao(tmp_path):
    path = tmp_path / "products.json"
    path.write_text("[]", encoding="utf-8")
    repository = ProductRepository(path)
    product = {"id": "p1", "name": "Livro", "price": 50, "stock": 3}

    assert repository.add(product) == product
    assert repository.find_by_id("p1")["name"] == "Livro"
    updated = repository.update("p1", {"price": 60, "stock": 5})
    assert updated["price"] == 60
    assert repository.find_by_id("p1")["stock"] == 5


def test_rejeita_produto_duplicado(tmp_path):
    path = tmp_path / "products.json"
    path.write_text(json.dumps([{"id": "p1", "name": "Livro", "price": 50, "stock": 3}]), encoding="utf-8")
    repository = ProductRepository(path)
    with pytest.raises(ValueError, match="já cadastrado"):
        repository.add({"id": "p1", "name": "Outro", "price": 20, "stock": 1})
