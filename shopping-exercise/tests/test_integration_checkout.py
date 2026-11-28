import json
from unittest.mock import Mock

from cart import ShoppingCart
from checkout import Checkout
from payment import PaymentService
from product_repository import ProductRepository


def test_fluxo_integrado_carrinho_produtos_e_pagamento(tmp_path):
    path = tmp_path / "products.json"
    path.write_text(json.dumps([{"id": "p1", "name": "Teclado", "price": 150, "stock": 2}]), encoding="utf-8")
    repository = ProductRepository(path)
    cart = ShoppingCart(repository)
    bank = Mock()
    bank.authorize.return_value = {"approved": True, "transaction_id": "tx-100"}

    cart.add_product("p1", 2)
    result = Checkout(cart, PaymentService(bank)).checkout("customer-1", "pix")

    assert result.approved is True
    assert result.amount == 270
    assert cart.items == []
    bank.authorize.assert_called_once_with("customer-1", 270, "pix")


def test_pagamento_negado_preserva_carrinho(tmp_path):
    path = tmp_path / "products.json"
    path.write_text(json.dumps([{"id": "p1", "name": "Teclado", "price": 150, "stock": 2}]), encoding="utf-8")
    repository = ProductRepository(path)
    cart = ShoppingCart(repository)
    bank = Mock()
    bank.authorize.return_value = {"approved": False, "message": "Saldo insuficiente"}

    cart.add_product("p1")
    result = Checkout(cart, PaymentService(bank)).checkout("customer-1", "debito")

    assert result.approved is False
    assert len(cart.items) == 1
