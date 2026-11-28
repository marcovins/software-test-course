class BankApi:
    """Contrato da API bancária externa."""

    def authorize(self, customer_id, amount, payment_method):
        raise NotImplementedError
