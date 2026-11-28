from unittest.mock import Mock
import pytest

from payment import PaymentService


@pytest.mark.parametrize("method, expected", [("pix", 90), ("débito", 95), ("crédito", 110), ("boleto", 105)])
def test_calcula_desconto_ou_adicional(method, expected):
    service = PaymentService(Mock())
    assert service.total_with_fee(100, method) == expected


def test_pagamento_delega_autorizacao_para_api():
    bank = Mock()
    bank.authorize.return_value = {"approved": True, "transaction_id": "tx1"}
    result = PaymentService(bank).pay("customer-1", 100, "pix")
    bank.authorize.assert_called_once_with("customer-1", 90, "pix")
    assert result.approved is True
    assert result.transaction_id == "tx1"


def test_rejeita_forma_de_pagamento_invalida():
    with pytest.raises(ValueError):
        PaymentService(Mock()).total_with_fee(100, "cheque")
