import random
import sqlite3
con = sqlite3.connect('accountdetails.db')
c = con.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS Accounts (
    account_no INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    pin INTEGER NOT NULL,
    balance INTEGER NOT NULL
)
""")

c.execute("""
CREATE TABLE IF NOT EXISTS Transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    account_no INTEGER NOT NULL,
    type TEXT NOT NULL,
    amount INTEGER NOT NULL,
    FOREIGN KEY (account_no) REFERENCES Accounts(account_no)
)
""")
con.commit()

def verificationsystem():
    verifyaccountno = int(input("Enter Your Account No: "))
    verifypin = int(input("Enter Your Pin: "))
    c.execute("SELECT * FROM Accounts WHERE account_no=? AND pin=?", (verifyaccountno, verifypin))
    verified = c.fetchone()
    if verified:
        print("Verification Successful")
        return verifyaccountno
    else:
        print("Incorrect Account No or Pin")
        return None
def adminverificationsystem():
    verifyadminno = int(input("Enter Your Admin No: "))
    verifyadminpin = int(input("Enter Your Pin"))
    if verifyadminno == 1 and verifyadminpin == 999:
        print("Here Is The List Of All Accounts")
        return True
    else:
        print("Wrong Admin Id & Pin")
        return None
menu = int(input(
    "1. Create Account\n"
    "2. Deposit Money\n"
    "3. Withdraw Money\n"
    "4. Check Balance\n"
    "5. View All Accounts\n"
    "6. Exit\n> "
))

if menu == 1:
    name = input("Write Your Name: ")
    accountno = random.randint(1, 99)
    print("Minimum Deposit Should Be PKR 500")
    initialdeposit = int(input("Enter Initial Deposit: "))
    pin = random.randint(1000, 9999)

    c.execute("INSERT INTO Accounts (account_no, name, pin, balance) VALUES (?, ?, ?, ?)",
              (accountno, name, pin, initialdeposit))
    c.execute("INSERT INTO Transactions (account_no, type, amount) VALUES (?, 'Deposit', ?)",
              (accountno, initialdeposit))
    con.commit()

    print("\nAccount Created Successfully")
    print(f"Name: {name}")
    print(f"Account No: {accountno}")
    print(f"Pin: {pin}")
    print("Keep your Pin Safe\nThank You For Creating Account With AHB Limited")

elif menu == 2:
    for i in range (1, 4):
       verified = verificationsystem()
       if verified:
           break
       elif not verified:
           print("You Have Reached Your Try Limit, Try Again Later")
    if verified:
        deposit = int(input("Write Amount You Want To Deposit: "))
        c.execute("UPDATE Accounts SET balance = balance + ? WHERE account_no = ?", (deposit, verified))
        c.execute("INSERT INTO Transactions (account_no, type, amount) VALUES (?, 'Deposit', ?)", (verified, deposit))
        con.commit()
        c.execute("SELECT balance FROM Accounts WHERE account_no=?", (verified,))
        print("New Balance:", c.fetchone()[0])

elif menu == 3:
    for i in range (1, 4):
       verified = verificationsystem()
       if verified:
           break
       elif not verified:
           print("You Have Reached Your Try Limit, Try Again Later")
    if verified:
        withdraw = int(input("Write Amount You Want To Withdraw: "))
        c.execute("SELECT balance FROM Accounts WHERE account_no=?", (verified,))
        balance = c.fetchone()[0]
        if balance >= withdraw:
            c.execute("UPDATE Accounts SET balance = balance - ? WHERE account_no = ?", (withdraw, verified))
            c.execute("INSERT INTO Transactions (account_no, type, amount) VALUES (?, 'Withdrawal', ?)", (verified, withdraw))
            con.commit()
            print("Withdrawal Successful")
        else:
            print("Insufficient Balance")

elif menu == 4:
    for i in range (1, 4):
       verified = verificationsystem()
       if verified:
           break
       elif not verified:
           print("You Have Reached Your Try Limit, Try Again Later")
    if verified:
        what = int(input("1. Check Balance\n2. Get Bank Statement\n> "))
        if what == 1:
            c.execute("SELECT balance FROM Accounts WHERE account_no=?", (verified,))
            print("Your Current Balance Is:", c.fetchone()[0])
        elif what == 2:
            c.execute("SELECT type, amount FROM Transactions WHERE account_no=?", (verified,))
            transactions = c.fetchall()
            print("\n--- Transactional History ---")
            for t in transactions:
                print(f"{t[0]}: PKR {t[1]}")

elif menu == 5:
    for i in range (1, 4):
       verified = adminverificationsystem()
       if verified:
           print("Here IS Accounts List: ")
           break
       elif not verified:
           print("You Have reached Your Try Limit, Try Again Later")
    c.execute("SELECT account_no, name, balance FROM Accounts")
    rows = c.fetchall()
    for row in rows:
        print(f"Account No: {row[0]} | Name: {row[1]} | Balance: {row[2]}")

elif menu == 6:
    print("Exited Successfully")

con.commit()
con.close()