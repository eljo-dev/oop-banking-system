from storage.load_accounts import load_account
from auth.registration import register_customer
from auth.login import login_customer
from banking.balance import check_balance
from banking.deposit import make_deposit
from banking.withdraw import make_withdrawal

accounts_list = load_account()
while True:
    print('1. Register\n2. Login\n3. Exit')
    try:
        option = int(input('Enter an option: '))
    except ValueError:
        print('Choose a correct option')
        continue
    if option == 1:
        register_customer(accounts_list)
    elif option == 2:
        current_user = login_customer(accounts_list)
        if current_user:
            print('Login successful')
            while True:
                print('1. Check balance\n2. Deposit\n3. Withdraw\n4. Logout')
                try:
                    choice = int(input('Enter a choice: '))
                except ValueError:
                    print('Choose the correct choice')
                if choice == 1:
                    check_balance(current_user)
                elif choice == 2:
                    make_deposit(current_user, accounts_list)
                elif choice == 3:
                    make_withdrawal(current_user, accounts_list)
                elif choice == 4:
                    print('Logging out.....')
                    break
                else:
                    print('Choose correctly')
        else:
            print('No account found!')
    elif option == 3:
        print('Thank you for choosing us😊!')
        break