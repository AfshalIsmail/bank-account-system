# ===Bank Acccount System menu====
Account=[]
def create_account():
    account_no=input("Enter account number")
    name=input("Enter users name:")
    balance=int(input("Input the starting balance"))
    account={
        "Account_no":account_no,
        "Information":{
            "Name":name,
            "Balance":balance,
            "transactions":[

            ]
        }
    }
    Account.append(account)
    print(Account)

def deposit_money():
    account_no=input("Enter the account_no")
    for account in Account:
        if account['Account_no']==account_no:
           amount=int(input("Enter the amount to be deposited:"))
           account['Information']['Balance']+=amount
           account['Information']['transactions'].append({
            "type":"deposit",
            "Amount":amount,
            "After_balance":account['Information']['Balance']
        })
           print("deposit successful:New Balance:",account['Information']['Balance'])
           break
    else:
            print("Account not found")

def withdraw_money():
    account_no=input("Enter user's account_no:") 
    for account in Account:
        if account['Account_no']==account_no:
            amount=int(input("Enter the money to be withdraw:"))
            if account['Information']['Balance']>=amount:
                account['Information']['Balance']-=amount
                account['Information']['transactions'].append({
                    "type":"with_draw",
                    "Amount":amount,
                    "After_balance":account['Information']["Balance"]
                })
                print("WithDraw Successful!New Balance:",account['Information']['Balance'])
                break
            else:
               print(" insufficient balance")    
    else:
            print("Account not found")

def check_balance():
    account_no=input("Enter user's account_no:")
    for account in Account:
        if account['Account_no']==account_no:
            print("Balance",account['Information']['Balance'])
            break

    else:
        print("Account not found")
def trans_history():
    account_no=input("Enter user's account_no:")
    for account in Account:
        if account['Account_no']==account_no:
           print("Transaction History",account['Information']['transactions'])
           break
    else:
        print("Account not found")
def view_accounts():
    for account in Account:
        print(f"Account_no:{account['Account_no']}")
        print(f"Name:{account['Information']['Name']}")
        print(f"Balance:{account['Information']['Balance']}")
        print(f"Transactions:{account['Information']['transactions']}")
        for transaction in account["Information"]['transactions']:
            print("Type:",transaction['type'])
            print("Amount:",transaction['Amount'])
            print("After_balance:",transaction['After_balance'])
            print("========")

while True:
    print("1,create account")
    print("2,deposit money")
    print("3,withdraw money")
    print("4,Check Balance")
    print("5,View Transaction History")
    print("6,View all accounts")
    print("7,Exit")

    choice=input("Enter your choice")

    if choice=="1":
        create_account()
    
    elif choice=="2":
        deposit_money()
    elif choice=="3":
        withdraw_money()
    elif choice=="4" :
        check_balance()      

    elif choice=="5":
        trans_history()   
    elif choice=="6":
        view_accounts()
    elif choice=="7":
        print("exit programe")
        break