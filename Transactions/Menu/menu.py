from models.user import User as us
from models.admin import Admin as ad
from models.records import Records as rec
import Convert as cv
from time import sleep
import persistence.records_store as rs
import persistence.users_store as uss


def login():
    print("Welcome to the banking system")
    user_id = input("insert your ID (insert add to add user): ")

    if user_id == "add":
        add_user_menu()
        return login()

    elif user_id not in us.Users_by_id:
        print("Invalid ID. Please try again.")
        return login()
    else:
        print(f"welcome back {us.Users_by_id[user_id].name}")
        return us.Users_by_id[user_id]


def deposit_menu(current_user):
    print("----------------------Deposit Menu----------------------")
    amount = float(input("insert the amount to deposit: "))
    if amount <= 0:
        amount = input("Invalid amount. Please enter a positive number.")

    # currency input and validation
    currency = input("insert the currency (1 to see available currencies): ")

    if currency == "1":
        cv.show_available_currencies()
        currency = input("insert the currency code: ")
    elif currency not in cv.Rates:
        currency = input("Invalid currency, try again")

    print("Processing your deposit...")
    sleep(5)
    us.deposit(current_user.id, amount, currency)
    uss.save_users()
    rs.save_records()


def withdraw_menu(current_user):
    print("----------------------Withdraw Menu----------------------")
    amount = float(input("insert the amount to withdraw: "))
    if amount <= 0:
        amount = input("Invalid amount. Please enter a positive number.")

    # currency input and validation
    currency = input("insert the currency (1 to see available currencies): ")

    if currency == "1":
        cv.show_available_currencies()
        currency = input("insert the currency code: ")
    elif currency not in cv.Rates:
        currency = input("Invalid currency, try again")

    print("Processing your withdrawal...")
    sleep(5)
    us.withdraw(current_user.id, amount, currency)
    uss.save_users()
    rs.save_records()


def transaction_menu(current_user):
    print("----------------------Transaction Menu----------------------")

    # recipient ID input and validation
    to_id = int(input("insert the recipient's ID: "))
    if to_id not in us.Users_by_id:
        to_id = int(input("Invalid recipient ID. Please enter a valid ID: "))

    # amount input and validation
    amount = float(input("insert the amount to transfer: "))
    if amount <= 0:
        amount = input("Invalid amount. Please enter a positive number.")

    # currency input and validation
    currency = input("insert the currency (1 to see available currencies): ")

    if currency == "1":
        cv.show_available_currencies()
        currency = input("insert the currency code: ")
    elif currency not in cv.Rates:
        currency = input("Invalid currency, try again")

    print("Processing your transaction...")
    sleep(5)
    us.transaction(current_user.id, amount, to_id, currency)
    uss.save_users()
    rs.save_records()


def delete_menu(current_user):
    print("----------------------Delete User Menu----------------------")
    to_id = int(input("insert the ID of the user to delete: "))
    if to_id not in us.Users_by_id:
        to_id = int(input("Invalid user ID. Please enter a valid ID: "))

    print("Processing the deletion...")
    sleep(5)
    ad.delete_user(current_user.id, to_id)
    uss.save_users()
    rs.save_records()


def modify_menu(current_user):
    print("----------------------Modify User Balance Menu----------------------")

    # recipient ID input and validation
    to_id = int(input("insert the ID of the user to modify: "))
    if to_id not in us.Users_by_id:
        to_id = int(input("Invalid user ID. Please enter a valid ID: "))

    # ammount input and validation
    amount = float(input("insert the new balance: "))
    if amount <= 0:
        amount = input("Invalid amount. Please enter a positive number.")

    # currency input and validation
    currency = input("insert the currency: ")
    sleep(3)
    print("press 1 to see the available currencies")
    if currency == "1":
        cv.show_available_currencies()
        currency = input("insert the currency code: ")
    elif currency not in cv.Rates:
        currency = input("Invalid currency, try again")

    # call function
    print("Processing the modification...")
    sleep(5)
    ad.modify_user_balance(current_user.id, to_id, amount, currency)
    uss.save_users()
    rs.save_records()


def show_records_menu():
    print("----------------------Show Records Menu----------------------")
    rec.show_record()


def show_info_menu(current_user):
    print("----------------------Show User Info Menu----------------------")
    us.show_info(current_user.id)


def add_user_menu():
    print("----------------------Add User Menu----------------------")
    name = input("insert the new user's name: ")
    currency = input("insert the new user's prefered currency (1 to see al currencies): ")
    if currency == "1":
        cv.show_available_currencies()
        currency = input("insert the currency code: ")
    elif currency not in cv.Rates:
        currency = input("Invalid currency, try again")

    print("Processing the new user...")
    sleep(3)
    user = us(name, currency)
    uss.save_users()
    rs.save_records()
    print(f"User {name} added successfully with ID {user.id}.")


def main_menu():
    current_user = login()

    while True:
        print("\n----------------------Main Menu----------------------")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Transaction")
        print("4. Show User Info")
        if current_user.role == "admin":
            print("5. Delete User")
            print("6. Modify User Balance")
            print("7. Show Records")
        print("0. Exit")

        choice = input("Please select an option: ")

        if choice == "1":
            deposit_menu(current_user)
            choice = input("Want to make another move? (y/n): ")
            if choice.lower() == "y":
                continue
            elif choice.lower() == "n":
                print("Thank you for using the banking system. Goodbye!")
                break
            else:
                print("Invalid option. Returning to main menu.")
                continue

        elif choice == "2":
            withdraw_menu(current_user)
            choice = input("Want to make another move? (y/n): ")
            if choice.lower() == "y":
                continue
            elif choice.lower() == "n":
                print("Thank you for using the banking system. Goodbye!")
                break
            else:
                print("Invalid option. Returning to main menu.")
                continue
        elif choice == "3":
            transaction_menu(current_user)
            choice = input("Want to make another move? (y/n): ")
            if choice.lower() == "y":
                continue
            elif choice.lower() == "n":
                print("Thank you for using the banking system. Goodbye!")
                break
            else:
                print("Invalid option. Returning to main menu.")
                continue
        elif choice == "4":
            show_info_menu(current_user)
            choice = input("Want to make another move? (y/n): ")
            if choice.lower() == "y":
                continue
            elif choice.lower() == "n":
                print("Thank you for using the banking system. Goodbye!")
                break
            else:
                print("Invalid option. Returning to main menu.")
                continue
        elif choice == "5" and current_user.role == "admin":
            delete_menu(current_user)
            choice = input("Want to make another move? (y/n): ")
            if choice.lower() == "y":
                continue
            elif choice.lower() == "n":
                print("Thank you for using the banking system. Goodbye!")
                break
            else:
                print("Invalid option. Returning to main menu.")
                continue
        elif choice == "6" and current_user.role == "admin":
            modify_menu(current_user)
            choice = input("Want to make another move? (y/n): ")
            if choice.lower() == "y":
                continue
            elif choice.lower() == "n":
                print("Thank you for using the banking system. Goodbye!")
                break
        elif choice == "7" and current_user.role == "admin":
            show_records_menu()
        elif choice == "0":
            print("Thank you for using the banking system. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")
