EXCHANGE_RATES = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "INR": 83.10,
    "JPY": 156.40,
    "AUD": 1.52,
    "CAD": 1.36,
    "CNY": 7.10,
    "RAND":0.28,
}

def convert(amount, base, target):
    if base not in EXCHANGE_RATES or target not in EXCHANGE_RATES:
        return None

    
    usd = amount / EXCHANGE_RATES[base]
    result = usd * EXCHANGE_RATES[target]
    return result


def run_converter():
    print("======= OFFLINE CURRENCY CONVERTER =======")
    print("Available currencies:", ", ".join(EXCHANGE_RATES.keys()))
    print("==========================================")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount!")
        return

    base = input("Convert FROM (e.g., USD): ").upper()
    target = input("Convert TO (e.g., EUR): ").upper()

    result = convert(amount, base, target)

    if result is None:
        print("\nError: Unsupported currency code.")
        return

    print(f"\n{amount} {base} = {result:.2f} {target}")
    print("==========================================")


if __name__ == "__main__":
    run_converter()
