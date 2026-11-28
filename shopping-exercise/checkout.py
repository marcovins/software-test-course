from payment import PaymentResult


class Checkout:
    def __init__(self, cart, payment_service):
        self.cart = cart
        self.payment_service = payment_service

    def checkout(self, customer_id, payment_method):
        if not self.cart.items:
            raise ValueError("Carrinho vazio")
        result = self.payment_service.pay(customer_id, self.cart.subtotal(), payment_method)
        if result.approved:
            self.cart.clear()
        return result
