from storage.update_accounts import update_account
def make_deposit(current_user, accounts_list):
    try:
        deposit = int(input('Enter deposit amount: '))
        if deposit <= 0:
            print('You cannot deposit a negative amount')
        else:
            balance = deposit + current_user.balance
            current_user.balance = balance
            update_account(accounts_list)
            print(balance)
            print(current_user.balance)
    except ValueError:
        print('Enter a correct amount')