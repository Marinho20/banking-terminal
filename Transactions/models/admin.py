from models.user import User
from models.records import Records
import Convert as cv


class Admin(User):

    def __init__(self, name, prefered_currency):
        super().__init__(name, prefered_currency, role="admin")

    def show_all_users():
        if User.Users:
            for user in User.Users:
                print(
                    f"User ID: {user.id}, Name: {user.name}, Balance: {user.balance:.2f} {user.prefered_currency}, Role: {user.role}"
                )
        else:
            print("No users found.")

    def delete_user(admin_id, to_id):
        admin_ = User.Users_by_id.get(admin_id)
        user = User.Users_by_id.get(to_id)
        if admin_ and admin_.role == "admin" and user in User.Users:
            User.Users.remove(user)
            del User.Users_by_id[user.id]
            print(f"User {user.name} (ID: {user.id}) has been deleted.")
            new_record = Records(admin_, user, 0, user.prefered_currency, "delete")
            Records.Records.append(new_record)

        ## to handle errors

        elif admin_ and admin_.role != "admin":
            print("Only admins can delete users.")

        elif user.role == "admin":
            print("Admin user cannot be deleted.")
        elif user not in User.Users:
            print("User not found.")

    def modify_user_balance(admin_id, to_id, amount, currency):
        admin_ = User.Users_by_id.get(admin_id)
        user_ = User.Users_by_id.get(to_id)
        if admin_ and admin_.role == "admin" and user_ in User.Users:
            if amount >= 0 and currency in cv.Rates:
                user_.balance = cv.convert_currency(
                    amount, currency, user_.prefered_currency
                )
                print(
                    f"User {user_.name} ID: {user_.id} balance has been modified to {user_.balance:.2f} {user_.prefered_currency}."
                )
                new_record = Records(
                    admin_, user_, user_.balance, user_.prefered_currency, "modify"
                )
                Records.Records.append(new_record)

        ## to handle errors
        elif admin_ and admin_.role != "admin":
            print("Only admins can modify balances.")

        elif user_ not in User.Users:
            print("User not found.")
        elif amount < 0:
            print("Invalid amount.")
        elif currency not in cv.Rates:
            print("Invalid currency.")
