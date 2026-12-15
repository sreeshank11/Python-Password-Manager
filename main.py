
from password_manager import PasswordManager
from getpass import getpass


def main():

    print("===== PYTHON PASSWORD MANAGER =====")

    master_password = getpass("Enter your master password: ")

    if not master_password:
        print("Master password cannot be empty!")
        return

    try:
        manager = PasswordManager(master_password)

    except ValueError as error:
        print(error)
        return

    while True:

        print("\n===== MENU =====")
        print("1. Add Account")
        print("2. View All Accounts")
        print("3. Search Account")
        print("4. Delete Account")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            website = input("Enter website: ")
            username = input("Enter username: ")
            password = getpass("Enter account password: ")

            if website and username and password:
                manager.add_account(website, username, password)
            else:
                print("All fields are required!")

        elif choice == "2":
            manager.view_accounts()

        elif choice == "3":

            website = input("Enter website to search: ")
            manager.search_account(website)

        elif choice == "4":

            website = input("Enter website to delete: ")
            manager.delete_account(website)

        elif choice == "5":
            print("Thank you for using Password Manager!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
  
