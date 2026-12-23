# ATM Machine program in python.

pin = input("UPI PIN daalein : ")

if pin == "900900":
    balance = 50000
    print("Welcome!")
    print("Total Amounnt in your AccountL", balance)

    amount = int(input("Enter Withdrawal Amount: "))

    if amount % 100  != 0:
        print("Invalid amount! Sirf 100 ke multiple allowed.")
    elif amount > balance:
        print("Low Balance.")
    else:
        balance = balance - amount
        print("Remaining Amount: ", balance)

        n500 = amount // 500
        amount = amount % 500

        n200 = amount // 200
        amount = amount % 200

        n100 = amount // 100

        print("500 rupees notes: ", n500)
        print("200 rupees notes: ", n200)
        print("100 rupees notes: ", n100)
        print("Total notes:", n500 + n200 + n100)
else:
    print("INCORRECT PIN")
