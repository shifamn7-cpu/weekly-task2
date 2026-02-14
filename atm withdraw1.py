#1)ATM WITHDRAWAL SYSTEM
balance=10000
print("ATM WITHDRAWAL SYSTEM")
print("Intial Balance:",balance)
while True:
    try:
        amount=input("\n Enter the withdrawal Amount(or type 'exit' to quit): ")
        if amount.lower()=="exit":
            print("thank you for using atm")
            break
        amount=float(amount)
        if amount <=0:
            raise ValueError("Withdrawal amount must be greater than zero")
        if amount>balance:
            raise Exception("Insufficient balance!")
        balance-=amount
        print("Withdrawal Successful.")
        print("Remaining Balance:",balance)
    except ValueError:
        print("X please enter a valid number.")
    except Exception as e:
        print("X",e)
