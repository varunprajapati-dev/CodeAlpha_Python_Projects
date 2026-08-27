STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 190
}

def show_stocks():
    print("\nAvailable stocks and prices:")
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol}: ${price}")

def get_portfolio():
    portfolio = {}

    while True:
        symbol = input("\nEnter stock symbol (or 'done' to finish): ").strip().upper()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print("Stock not available. Please choose from the listed stocks.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {symbol}: "))
            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        portfolio[symbol] = portfolio.get(symbol, 0) + quantity

    return portfolio

def calculate_total(portfolio):
    total = 0
    print("\nPortfolio Summary")
    print("-" * 35)

    for symbol, quantity in portfolio.items():
        value = STOCK_PRICES[symbol] * quantity
        total += value
        print(f"{symbol}: {quantity} x ${STOCK_PRICES[symbol]} = ${value}")

    print("-" * 35)
    print(f"Total Investment: ${total}")
    return total

def save_to_file(portfolio, total):
    with open("portfolio.txt", "w", encoding="utf-8") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("-" * 35 + "\n")
        for symbol, quantity in portfolio.items():
            value = STOCK_PRICES[symbol] * quantity
            file.write(f"{symbol}: {quantity} x ${STOCK_PRICES[symbol]} = ${value}\n")
        file.write("-" * 35 + "\n")
        file.write(f"Total Investment: ${total}\n")

    print("\nPortfolio saved to portfolio.txt")

def main():
    print("=== Stock Portfolio Tracker ===")
    show_stocks()

    portfolio = get_portfolio()

    if not portfolio:
        print("\nNo stocks were added.")
        return

    total = calculate_total(portfolio)
    save_to_file(portfolio, total)

if __name__ == "__main__":
    main()
