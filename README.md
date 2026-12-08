COMMAND LINE BANKING SYSTEM
A simple menu driven banking system where the customer can register,open accounts,deposit,withdraw and transfer money.
Data is saved to csv files.

INSTALLATION AND RUNNING
No extra package required.
git clone https://github.com/Henok5647/python-repo1.git
cd python-repo1
python Main.py

EXAMPLE USAGE
1)log in 2)register 3)quit
Enter your choice: 2
full name: Abel Kebede
contact number: 0911000000
password (min 6 characters):123456
confirm password:123456
Welcome to our bank! Your customer id is C1001

Enter your choice: 1
customer id: C1001
1)open account 2)deposit 3)withdraw 4)transfer 5)log out
Enter your choice: 1
type: 1
opening deposit (press Enter for 0): 500
opened savings account A2001

If a wrong id or password gives invalid customer id or password.

KEY FEATURES
Registers customers and login with customer id and password
Passwords are stored as salted hashes, never as plain texts
Open savings or current accounts
Deposits,withdraw and transfer money
Input validation and error handling
Data saved and loaded from csv files

FILES
main.py:-menu and user interface
bank.py:-a class that helps customers, accounts and transactions
storage:-csv read/write helper
class:-transactions,account and customer classes