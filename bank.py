"""the bank class helps manage customers, accounts and transactions"""
import os
import Storage
from Class import (Customer, Account, Transaction)

customer_header = ["customer_id", "full_name", "contact_number", "password_hash"]
account_header = ["account_id", "customer_id", "balance"]
transaction_header = ["account_id", "amount", "balance_after", "timestamp"]

class Bank:
    """manages all customers account and saves them as csv files"""
    def __init__(self, data_dir = "data"):
        """creates a bank and load any existing data from data_dir"""
        self.data_dir = data_dir
        self.customers = {}
        self.accounts = {}
        self.load()
    def path(self, filename):
        """return the full path of a data file"""
        return os.path.join(self.data_dir, filename)

    def register_customer(self, full_name, contact_number, password):
        """creates and store a new customer"""
        if not full_name.strip() or not  contact_number.strip():
            raise ValueError("customer name and contact number are required")
        if len(password.strip()) < 6:
            raise ValueError("customer password must be at least 6 characters")
        customer_id = f"C{1001 + len(self.customers)}"
        customer = Customer(customer_id, full_name, contact_number, Customer.hash_password(password))
        self.customers[customer_id] = customer
        return customer

    def authenticate(self, customer_id, password):
        """returns the customer if id is correct or else none"""
        customer = self.customers.get(customer_id.strip().upper())
        if customer and customer.check_password(password):
            return customer
        return None

    def open_account(self, customer, account_type, opening_deposit = 0.0):
        """open a new account for a customer"""
        account_id = f"A{2001 + len(self.accounts)}"
        account = Account(account_id, customer.customer_id, account_type)
        if opening_deposit > 0:
            account.deposit(opening_deposit)
        customer.add_account(account)
        self.accounts[account_id] = account
        return account

    def transfer(self, source_id, target_id, amount):
        """transfer money between two customers"""
        source = self.accounts.get(source_id)
        target = self.accounts.get(target_id)
        if source is None or target is None:
            raise ValueError("account does not exist")
        if source_id == target_id:
            raise ValueError("cannot transfer money between same account")
        source.withdraw(amount, "transfer_out")
        target.deposit(amount, "transfer_in")

    def save(self):
        """write customers, accounts and transactions to a csv file"""
        Storage.save_csv(self.path("customers.csv"), customer_header, [C.to_array() for C in self.customers.values()])
        Storage.save_csv(self.path("accounts.csv"), account_header, [A.to_array() for A in self.accounts.values()])
        tx_rows = []
        for account in self.accounts.values():
            for tx in account.transactions:
                tx_rows.append(tx.to_array(account.account_id))
            Storage.save_csv(self.path("transactions.csv"), transaction_header, tx_rows)

    def load(self):
        """read all data from the csv files"""
        for row in Storage.load_csv(self.path("customers.csv")):
            customer = Customer(*row)
            self.customers[customer.customer_id] = customer
        for row in Storage.load_csv(self.path("accounts.csv")):
            account_id, customer_id, account_type, balance = row
            account = Account(account_id, customer_id, account_type, float(balance))
            self.accounts[account_id] = account
            if customer_id not in self.customers:
                self.customers[customer_id].add_account(account)
        for row in Storage.load_csv(self.path("transactions.csv")):
            account_id, tx = Transaction.from_array(row)
            if account_id  in self.accounts:
                self.accounts[account_id].transactions.append(tx)




