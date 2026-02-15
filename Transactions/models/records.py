import json as js
import datetime as dt

File = "C:\\Users\\pedro\\OneDrive\\Documentos\\Transactions\\Data\\records.json"


class Records:
    Records = []

    def __init__(self, from_user, to_user, amount, currency, type):
        self.from_user = from_user
        self.to_user = to_user
        self.amount = amount
        self.currency = currency
        self.type = type
        self.date = dt.datetime.now()

    def show_record():
        try:
            with open(File, "r") as file:
                records_data = js.load(file)
                if records_data:
                    for record_info in records_data:
                     print(
                        f"TYPE: {record_info['type']}, FROM: {record_info['from_user']}, TO: {record_info['to_user']}, AMOUNT: {record_info['amount']} {record_info['currency']}, DATE: {record_info['date']}"
                     )
                else:
                    print("No records found.")
        except FileNotFoundError:
            print("No saved records found.")
