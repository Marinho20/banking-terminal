import Convert as cv
from models.records import Records

class User:
    id_max = 0
    id_counter = id_max + 1
    Users_by_id = {}
    Users = []

    def __init__(self, name, prefered_currency, role="user"):
        self.name = name
        self.id = User.id_counter
        User.id_counter += 1
        User.Users.append(self)
        self.balance = 0
        self.role = role

        # errors hanfling for invalid currency input, default to USD if invalid
        if prefered_currency in cv.Rates:
            self.prefered_currency = prefered_currency
        else:
            print("Invalid currency. Setting to USD by default.")
            self.prefered_currency = "USD"

    def show_info(from_id):
        _user = User.Users_by_id.get(from_id)
        if _user:
            print(
                f"User ID: {_user.id}, Name: {_user.name}, Balance: {_user.balance:.2f} {_user.prefered_currency}, Role: {_user.role}"
            )
        else:
            print("User not found.")

    def deposit(from_id, amount, currency):
        _user = User.Users_by_id.get(from_id)
        if _user:
            if amount > 0 and currency in cv.Rates:
                _user.balance += cv.convert_currency(
                    amount, currency, _user.prefered_currency
                )
                print(
                    f"Deposited: {amount} {currency}. New Balance: {_user.balance:.2f} {_user.prefered_currency}"
                )
                new_record = Records(_user, None, amount, currency, "deposit")
                Records.Records.append(new_record)
                print("Deposit successful")

            ## to handle invalid inputs

            elif amount <= 0:
                print("Invalid deposit amount.")
            elif currency not in cv.Rates:
                print("Invalid currency.")
        else:
            print("User not found.")

    def withdraw(from_id, amount, currency):
        _user = User.Users_by_id.get(from_id)
        if _user:
            if 0 < amount <= _user.balance and currency in cv.Rates:
                _user.balance -= cv.convert_currency(
                    amount, currency, _user.prefered_currency
                )
                print(
                    f"Withdrew: {amount} {currency}. New Balance: {_user.balance:.2f} {_user.prefered_currency}"
                )
                new_record = Records(_user, None, amount, currency, "withdraw")
                Records.Records.append(new_record)
                print("Withdrawal successful")

            ## to handle invalid inputs

            elif amount <= 0:
                print("Invalid withdrawal amount.")
            elif amount > _user.balance:
                print("Insufficient balance.")
            elif currency not in cv.Rates:
                print("Invalid currency.")
        else:
            print("User not found.")

    def transaction(from_id, amount, to_id, currency):
        from_user = User.Users_by_id.get(from_id)
        to_user = User.Users_by_id.get(to_id)
        if from_user and to_user:
            if 0 < amount <= from_user.balance and currency in cv.Rates:
                from_user.balance -= cv.convert_currency(
                    amount, currency, from_user.prefered_currency
                )
                to_user.balance += cv.convert_currency(
                    amount, currency, to_user.prefered_currency
                )
                print(
                    f"Transferred: {amount} {currency} from {from_user.name} (ID: {from_user.id}) to {to_user.name} (ID: {to_user.id}). {from_user.name}New Balance: {from_user.balance:.2f} {from_user.prefered_currency}, {to_user.name} New Balance: {to_user.balance:.2f} {to_user.prefered_currency}"
                )
                new_record = Records(
                    from_user, to_user, amount, currency, "transaction"
                )
                Records.Records.append(new_record)
                print("Transaction successful")

            ## to handle invalid inputs

            elif amount <= 0:
                print("Invalid transfer amount.")
            elif amount > from_user.balance:
                print("Insufficient balance.")
            elif currency not in cv.Rates:
                print("Invalid currency.")

