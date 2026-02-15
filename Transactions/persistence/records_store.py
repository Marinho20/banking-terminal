import json as js
from models.records import Records
from models.user import User
import datetime as dt

File = "C:\\Users\\pedro\\OneDrive\\Documentos\\Transactions\\Data\\records.json"


def save_records():
    records_data = []
    for record in Records.Records:
        record_info = {
            "from_user": record.from_user.name if record.from_user else None,
            "to_user": record.to_user.name if record.to_user else None,
            "amount": record.amount,
            "currency": record.currency,
            "type": record.type,
            "date": record.date.isoformat(),
        }
        records_data.append(record_info)

    with open(File, "w") as file:
        js.dump(records_data, file, indent=4)



def load_records():
    try:
        with open(File, "r") as file:
            records_data = js.load(file)

        for record_info in records_data:
            from_user = next(
                (user for user in User.Users if user.name == record_info["from_user"]),
                None,
            )
            to_user = next(
                (user for user in User.Users if user.name == record_info["to_user"]),
                None,
            )
            record = Records(
                from_user,
                to_user,
                record_info["amount"],
                record_info["currency"],
                record_info["type"],
            )
            record.date = dt.datetime.fromisoformat(record_info["date"])
            Records.Records.append(record)
    except FileNotFoundError:
        print("No saved records found. Starting with an empty records list.")
