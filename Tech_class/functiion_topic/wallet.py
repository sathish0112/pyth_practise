balance = 1000
def spend_money(a):
    global balance
    balance += a
    print("inside is",balance)

spend_money(200)
print("outside is", balance)