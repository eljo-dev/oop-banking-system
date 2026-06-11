class Account():
    def __init__(self, full_name, account_number, password, balance):
        self.full_name = full_name
        self.account_number = account_number
        self.password = password
        self.balance = balance
def next_account(n):
    return n + 1