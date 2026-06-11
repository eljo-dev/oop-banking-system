from accounts.account_file import next_account
from accounts.account_file import Account
from storage.save_accounts import save_account

def register_customer(accounts_list):
        if len(accounts_list)>0:
            start_account = max(account.account_number for account in accounts_list)
        else:
            start_account = 100
        account_number = next_account(start_account)
        full_name = input('Enter full name: ')
        password = input('Enter password: ')
        balance = 100

        new_account = Account(full_name, account_number, password, balance)
        save_account(new_account)
        accounts_list.append(new_account)
        #accounts_list = load_account()
        print('Account number: ', account_number)
        return new_account