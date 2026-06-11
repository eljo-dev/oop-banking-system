from accounts.account_file import Account
def load_account():
    accounts_list = []
    with open('storage/accounts.txt', 'r') as file:
        for line in file:
            account_number, full_name, password, balance = line.split(',')
            account_number = account_number.strip()
            full_name = full_name.strip()
            password = password.strip()
            balance = balance.strip()
            acc_number = int(account_number)
            bal = int(balance)
            account = Account(full_name, acc_number, password, bal)
            accounts_list.append(account)
        return accounts_list 