def get_choices():
    User_balance = int(input("Enter the account balance:"))
    withdraw_amt = int(input("Enter the amt to be withdraw:"))
    return {"balance": User_balance, "amt_withdraw": withdraw_amt}
def check_balance(balance,amt_withdraw):
    if amt_withdraw<=0:
        print("Invalid withdrawal amount")
    elif amt_withdraw>balance:
        print("Insufficient balance")
    elif amt_withdraw==balance:  
        print("Withdrawal successful. Your balance is zero")
    else:
        print("Withdrawal successful")
choices = get_choices()
result = check_balance(choices["balance"], choices["amt_withdraw"])
