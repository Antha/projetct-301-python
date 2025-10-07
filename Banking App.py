class Bank:
    def __init__(self, initial_amount):
        self._balance = float(initial_amount)
        self._transaction_log = []

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        try:
            amount = float(amount)
        except ValueError:
            print("Invalid deposit amount.")
            return
        self._balance += amount
        self.log_transaction(f"Deposit: +{amount:.2f}")

    def withdraw(self, amount):
        try:
            amount = float(amount)
        except ValueError:
            print("Invalid withdrawal amount.")
            return
        if amount > self._balance:
            print("Insufficient funds.")
            return
        self._balance -= amount
        self.log_transaction(f"Withdraw: -{amount:.2f}")

    def log_transaction(self, transaction_str):
        self._transaction_log.append(transaction_str)
        with open("transaction_log.txt", "a") as file:
            file.write(transaction_str + f" | Balance: {self._balance:.2f}\n")

    def show_balance(self):
        print(f"Current Balance: Rp {self._balance:.2f}")

    def show_last_transactions(self, count=5):
        print("\nLast Transactions:")
        for tx in self._transaction_log[-count:]:
            print(tx)

    def show_all_transactions_from_file(self):
        print("\n📄 Semua Transaksi Tersimpan:")
        try:
            with open("transaction_log.txt", "r") as file:
                lines = file.readlines()
                if not lines:
                    print("Belum ada transaksi.")
                else:
                    for line in lines:
                        print(line.strip())
        except FileNotFoundError:
            print("File transaksi belum dibuat.")


# 🔁 Interaktif Loop
account = Bank(50.50)

while True:
    print("\n=== BANK MENU ===")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show Balance")
    print("4. Show Last Transactions")
    print("5. Tampilkan Semua Transaksi dari File")
    print("6. Exit")

    choice = input("Choose an option (1-6): ")

    if choice == "1":
        amount = input("Enter deposit amount: ")
        account.deposit(amount)
    elif choice == "2":
        amount = input("Enter withdrawal amount: ")
        account.withdraw(amount)
    elif choice == "3":
        account.show_balance()
    elif choice == "4":
        account.show_last_transactions()
    elif choice == "5":
        account.show_all_transactions_from_file()
    elif choice == "6":
        print("Thank you for using the bank system.")
        break
    else:
        print("Invalid choice. Please select 1–5.")