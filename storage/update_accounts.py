def update_account(accounts_list):
    with open('storage/accounts.txt', 'w') as file:
        for account in accounts_list:
            record = f'{account.account_number}, {account.full_name}, {account.password}, {account.balance}\n'
            file.write(record)