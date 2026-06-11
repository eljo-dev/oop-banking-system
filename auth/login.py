def login_customer(accounts_list):
    found = False
    try:
        login_account_number = int(input('Enter account number: '))
    except ValueError:
            print('Enter a number')
    login_password = input('Enter password: ')
    for account in accounts_list:
            if login_account_number == account.account_number:
                if login_password == account.password:
                    print('Login Successful')
                    return account
    if not found:
            print('Account not found')
            return None