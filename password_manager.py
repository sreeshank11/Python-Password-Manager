
from storage import Storage


class PasswordManager:

    def __init__(self, master_password):
        self.storage = Storage(master_password)
        self.accounts = self.storage.load()

    def add_account(self, website, username, password):
        account = {
            "website": website,
            "username": username,
            "password": password
        }

        self.accounts.append(account)
        self.storage.save(self.accounts)

        print("Account saved successfully!")

    def view_accounts(self):
        if not self.accounts:
            print("No saved accounts found.")
            return

        for index, account in enumerate(self.accounts, start=1):
            print(f"\nAccount {index}")
            print("Website:", account["website"])
            print("Username:", account["username"])
            print("Password:", account["password"])
            print("-------------------------")

    def search_account(self, website):
        for account in self.accounts:
            if account["website"].lower() == website.lower():
                print("\nAccount Found!")
                print("Website:", account["website"])
                print("Username:", account["username"])
                print("Password:", account["password"])
                return

        print("Account not found.")

    def delete_account(self, website):
        for account in self.accounts:
            if account["website"].lower() == website.lower():
                self.accounts.remove(account)
                self.storage.save(self.accounts)
                print("Account deleted successfully!")
                return

        print("Account not found.")
      
