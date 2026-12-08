"""command line interface"""
from bank import Bank, Account
from getpass import getpass

account_types = {"1": "savings", "2": "current"}

def read_amount(prompt):
    """ask for an amount and raises an error if it is not a number"""
    text = input(prompt).strip()
    try:
        return round(float(text), 2)
    except:
        raise ValueError("Invalid amount. Please enter a number")

def choose_account(customer) -> Account | None:
    """let the customer pick the account they want"""
    if not customer.accounts:
        print("No accounts available")
        return None
    for account in customer.accounts:
        print(f"{account.account_id} ({account.account_type})"
              f"{account.balance: .2f}")
    account = customer.find_account(input("account id").strip())
    if account is None:
        print("Account does not exist")
    return account

def register(bank):
    """register a new customer"""
    customer = bank.register_customer(input("full name: "), input("contact number: "), getpass("password(min 6 characters): "))
    if customer != getpass("confirm password: "):
        raise ValueError("Invalid password")
    print("welcome to our bank your customer id is"
          f"{customer.customer_id}")

def open_account(bank, customer):
    """open a new account"""
    print("1) savings 2) current")
    account_type = account_types.get(input("type: ").strip())
    if account_type is None:
        raise ValueError("Invalid account type")
    amount = read_amount("opening deposit(0 or none): ")
    account = bank.open_account(customer, account_type, amount)
    print(f"opened {account_type} account {account.account_id}")

def customer_menu(bank, customer):
    """run the customer menu"""
    while True:
        print("1)open account 2)deposit 3)withdraw 4)transfer 5)log out")
        choice = input("Enter your choice: ")
        try:
            if choice == "1":
                open_account(bank, customer)
            elif choice in ("2", "3"):
                account = choose_account(customer)
                if account:
                    amount = read_amount("amount: ")
                    if choice == "2":
                        account.deposit(amount)
                    else:
                        account.withdraw(amount)
                        print(f"done new balance: {account.balance:.2f}")
            elif choice == "4":
                source = choose_account(customer)
                if source:
                    target = input("send to account id: ")
                    bank.transfer(source.account_id, target, read_amount("amount: "))
                    print("transfer successful")
            elif choice == "5":
                bank.save()
                print("logged out")
                break
            else:
                print("Invalid choice")
        except ValueError as error:
            print(f"error: {error}")





def main():
    """program entry point"""
    bank = Bank()
    while True:
        print("1)log in 2)register 3)quit")
        choice = input("Enter your choice: ")
        try:
            if choice == "1":
                customer = bank.authenticate(input("customer id: "), getpass("password: "))
                if customer:
                    customer_menu(bank, customer)
                else:
                    print("Invalid customer id or password")
            elif choice == "2":
                register(bank)
                bank.save()
            elif choice == "3":
                bank.save()
                print("goodbye")
                break
            else:
                print("Invalid choice")
        except ValueError as error:
            print(f"error: {error}")


if __name__ == "__main__":
    main()



