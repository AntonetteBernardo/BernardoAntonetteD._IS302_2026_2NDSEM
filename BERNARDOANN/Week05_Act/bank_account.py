class BankAccount_adb:
    def __init__(self_adb, account_name_adb, balance_adb):
        self_adb.account_name_adb = account_name_adb
        self_adb.balance_adb = balance_adb
    
    def deposit_adb(self_adb, amount_adb):
        self_adb.balance_adb += amount_adb
        print("Deposit successful")
    
    def withdraw_adb(self_adb, amount_adb):
        if amount_adb <= self_adb.balance_adb:
            self_adb.balance_adb -= amount_adb
            print("Withdrawal successful")
        else:
            print("Insufficient balance")
    
    def display_balance_adb(self_adb):
        print("Balance:", self_adb.balance_adb)


account_adb = BankAccount_adb("Juan", 5000)
account_adb.deposit_adb(1000)
account_adb.withdraw_adb(2000)
account_adb.display_balance_adb()