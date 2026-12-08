from datetime import datetime
import hashlib
import hmac
import os


class Transaction:
    """creates a transaction of a single deposit, withdraw or transfer on an account"""
    credit_types = ["deposit", "transfer_in"]

    def __init__(self, tx_type, amount, balance_after, timestamp=None):
        """creates a transaction, timestamp defaults to the current time"""
        self.tx_type = tx_type
        self.amount = amount
        self.balance_after = balance_after
        self.timestamp = timestamp or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def is_credit(self):
        """return true if the transaction added money to the account"""
        return self.tx_type in self.credit_types

    def to_array(self, account_id):
        """returns the transaction as a list (account id first, matches from_array)"""
        return [account_id, self.tx_type, self.amount, self.balance_after, self.timestamp]

    @classmethod
    def from_array(cls, row):
        """rebuilds account id and transaction from a csv row"""
        account_id, tx_type, amount, balance_after, timestamp = row
        return account_id, cls(tx_type, float(amount), float(balance_after), timestamp)

    def __str__(self):
        """return a one line human-readable description"""
        sign = "+" if self.is_credit() else "-"
        return (f"{self.timestamp} | {self.tx_type:<12} | "
                f"{sign} {self.amount:>9.2f} | "
                f"Bal: {self.balance_after:>9.2f}")


class Account:
    """creates a bank account for a single customer"""

    def __init__(self, account_id, customer_id, account_type="savings", balance=0.0):
        if not customer_id:
            raise ValueError("customer id required")
        self.account_id = account_id
        self.customer_id = customer_id
        self.account_type = account_type
        self.balance = balance
        self.transactions = []

    @staticmethod
    def validate_amount(amount):
        """raises invalid amount error unless amount is a positive number"""
        if isinstance(amount, bool) or not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Invalid Amount")

    def deposit(self, amount, tx_type = "deposit"):
        """add money to the account and record the transaction"""
        self.validate_amount(amount)
        self.balance += amount
        self.transactions.append(Transaction(tx_type, amount, self.balance))

    def withdraw(self, amount, tx_type = "withdraw"):
        """remove money from the account and record the transaction"""
        self.validate_amount(amount)
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        self.transactions.append(Transaction(tx_type, amount, self.balance))

    def get_statement(self, limit=0):
        """returns the most recent transactions (all of them if limit is 0)"""
        if limit <= 0:
            return list(self.transactions)
        return self.transactions[-limit:]

    def to_array(self):
        """returns the account as a list"""
        return [self.account_id, self.customer_id, self.account_type, self.balance]


class Customer:
    """creates a customer with multiple accounts"""

    def __init__(self, customer_id, full_name, contact_no, password_hash = ""):
        self.customer_id = customer_id
        self.full_name = full_name
        self.contact_no = contact_no
        self.password_hash = password_hash
        self.accounts = []

    @staticmethod
    def hash_password(password, salt = None):
        """returns salt$hash a new random salt is made if none is given"""
        salt = salt or os.urandom(16).hex()
        digest = hashlib.pbkdf2_hmac(
            "sha256", password.encode("utf-8"), bytes.fromhex(salt), 100_000
        ).hex()
        return f"{salt}${digest}"

    def check_password(self, password):
        """returns True if the password is correct, False otherwise"""
        if "$" not in self.password_hash:
            return False
        salt = self.password_hash.split("$")[0]
        return hmac.compare_digest(self.password_hash, self.hash_password(password, salt))


    def add_account(self, account):
        """adds an account to the customer"""
        self.accounts.append(account)

    def find_account(self, account_id):
        """finds the account with the given id, or None"""
        for account in self.accounts:
            if account.account_id == account_id:
                return account
        return None

    def total_balance(self):
        """returns the total balance of the customer"""
        return sum(account.balance for account in self.accounts)

    def to_array(self):
        """return the customer as a list"""
        return [self.customer_id, self.full_name, self.contact_no, self.password_hash]



