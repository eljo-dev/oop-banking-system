def save_account(account):
    with open('storage/accounts.txt', 'a') as file:
        record = f'{account.account_number}, {account.full_name}, {account.password}, {account.balance}\n'
        file.write(record)