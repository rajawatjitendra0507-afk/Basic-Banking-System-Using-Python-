#small banking system using python-----

print("Welcome")
print("What action you want to do?")

Balance = 0

deposite_money = int(input("Enter the amount you want to deposite: "))

Balance += deposite_money

print(f"Total Balance: {Balance}")


Withdrow_money = int(input("Enter Your Withdrowl amount: "))

if Balance >= Withdrow_money :
    print("Money Withdrowel sucessfull :  ")
    print(f"Total Withdrowl amount : {Withdrow_money}")
    Balance -= Withdrow_money
    print(f"Current  balance : {Balance}")



if Balance > 0 :
      sent_money = int(input("Enter the total tranfer amount to send: "))
      total_money_transfer = sent_money
      print(f"Total Amount Sent: {total_money_transfer}")
      Balance -= sent_money
      print(f"Current Balance: {Balance}")

print("------Thanks For Banking In JP Morgan Co Operative Bank------")



