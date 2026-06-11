from storage.update_accounts import update_account
def make_withdrawal(current_user, accounts_list):
    try:
        withdraw = int(input('Enter withdrawal amount: '))
        if withdraw <= 0:
            print('You cannot withdraw a negative amount')
        else:
            if withdraw <= current_user.balance:
                balance  = current_user.balance - withdraw
                current_user.balance  = balance
                update_account(accounts_list)
                print(balance)
                print(current_user.balance)
            else:
                print('Insufficient funds')
    except ValueError:
        print('Enter a correct amount')
