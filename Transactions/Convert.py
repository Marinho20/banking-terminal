Rates = {
    "EUR": 0.85,
    "JPY": 110.0,   
    "USD": 1.0,
    "GBP": 0.75,
    "CNY": 6.55,
    "CHF": 0.92
}
currency_codes = {
    "Dollar": "USD",
    "Euro": "EUR",
    "Japanese Yen": "JPY",
    "British Pound": "GBP",
    "Chinese Yuan": "CNY",
    "Swiss Franc": "CHF"
}


def convert_currency(amount, from_currency, to_currency):    
    
    amount_in_usd = amount / Rates[from_currency]
    converted_amount = amount_in_usd * Rates[to_currency]
    return converted_amount


def show_available_currencies():
    i=1
    print("Available currencies:")
    for currency, code in currency_codes.items():
        print(f"{i}-{currency}({code})")
        i = i+1



