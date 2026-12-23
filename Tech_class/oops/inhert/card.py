class PaymentMethod:
    def __init__(self, amount):
        # TODO: Initialize base attribute 'amount'
        self.amount = amount

    def print_receipt(self):
        # TODO: Print receipt message showing total bill amount
        print("total bill amount is",self.amount)

class CashPayment(PaymentMethod):
    def __init__(self, amount, cash_given):
        # TODO: Pass 'amount' to parent class using super().__init__()
        super().__init__(amount)
        # TODO: Initialize child attribute 'cash_given'
        self.cash_given = cash_given
        

    def calculate_change(self):
        # TODO: Calculate and print change to return
        print(self.cash_given - self.amount)

class CardPayment(PaymentMethod):

    def __init__(self, amount, card_number_last4):
        # TODO: Pass 'amount' to parent class using super().__init__()
        super().__init__(amount)
        # TODO: Initialize child attribute 'card_number_last4'
        self.card_number_last4 = card_number_last4

    def swipe_card(self):
        # TODO: Print card processing message
        print(" your payment is processing",self.card_number_last4)
cash_order = CashPayment(amount=450, cash_given=500)
cash_order.print_receipt()
cash_order.calculate_change()

card_order = CardPayment(amount=700, card_number_last4=2278)
card_order.print_receipt()
card_order.swipe_card()










