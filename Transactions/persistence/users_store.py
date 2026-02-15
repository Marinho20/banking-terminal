import json as js
from models.user import User

File = "C:\\Users\\pedro\\OneDrive\\Documentos\\Transactions\\Data\\users.json"


def save_users():
    users_data = []
    for user in User.Users:
        user_info = {
            "id": user.id,
            "name": user.name,
            "balance": user.balance,
            "prefered_currency": user.prefered_currency,
            "role": user.role,
        }
        users_data.append(user_info)

    with open(File, "w") as file:
        js.dump(users_data, file, indent=4)

def load_users():
    try:
        with open(File, "r") as file:
            users_data = js.load(file)

        for user_info in users_data:
            user = User(
                name=user_info["name"],
                prefered_currency=user_info["prefered_currency"],
                role=user_info["role"],
            )
            user.id = user_info["id"]
            user.balance = user_info["balance"]

            # adds user to the dictionary with id as key
            User.Users_by_id[user.id] = user

        # ensure id_counter continues after loaded users
        if User.Users_by_id:
            User.id_counter = max(User.Users_by_id.keys()) + 1

    except FileNotFoundError:
        print("No saved users found. Starting with an empty user list.")
