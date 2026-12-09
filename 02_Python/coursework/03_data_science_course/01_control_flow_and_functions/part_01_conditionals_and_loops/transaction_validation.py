is_blocked = False
balance = 12000 # UAH
amount = 3500 # UAH
spent_today = 15000 # UAH

DAILY_LIMIT = 2000 #UAH
CONFIRMATION_FROM = 5000 # UAH

if is_blocked:
    print("Declined: the card is blocked.")
elif amount <= 0:
    print ("Declined: invalid amount.")
elif amount>balance:
    print (f"Declined: daily limit exeeded. You can spend {DAILY_LIMIT-spend-today} UAH more today.")
elif amount>=CONFIRMATION_EROM:
    print("Confirmation required: enter the code from SMS.")
else:
    print(f"Approved. Balance after payment: {balance-amount} UAH")