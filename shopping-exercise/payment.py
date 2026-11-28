from dataclasses import dataclass
import unicodedata


RATES = {"pix": -0.10, "debito": -0.05, "credito": 0.10, "boleto": 0.05}


@dataclass
class PaymentResult:
    approved: bool
    amount: float
    transaction_id: str | None = None
    message: str = ""


class PaymentService:
    def __init__(self, bank_api):
        self.bank_api = bank_api

    def total_with_fee(self, amount, method):
        method = "".join(c for c in unicodedata.normalize("NFD", method.lower()) if unicodedata.category(c) != "Mn")
        if method not in RATES:
            raise ValueError("Forma de pagamento inválida")
        return round(amount * (1 + RATES[method]), 2)

    def pay(self, customer_id, amount, method):
        method = "".join(c for c in unicodedata.normalize("NFD", method.lower()) if unicodedata.category(c) != "Mn")
        total = self.total_with_fee(amount, method)
        response = self.bank_api.authorize(customer_id, total, method)
        return PaymentResult(
            approved=response["approved"],
            amount=total,
            transaction_id=response.get("transaction_id"),
            message=response.get("message", ""),
        )
