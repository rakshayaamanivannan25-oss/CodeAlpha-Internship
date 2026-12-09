# Stock Portfolio Tracker - CodeAlpha Task 2

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "INFY": 150
}

print("Welcome to Stock Portfolio Tracker!")
print("Available stocks:", list(stock_prices.keys()))

portfolio = {}
total_value = 0

while True:
    stock = input("\nEnter stock name (type 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("This stock is not in the list!")
        continue

    try:
        qty = int(input(f"Enter quantity for {stock}: "))
    except:
        print("Please enter a valid number!")
        continue

    portfolio[stock] = portfolio.get(stock, 0) + qty
    print(f"{stock} added successfully!")

print("\n--- Your Portfolio ---")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_value += value
    print(f"{stock} : {qty} x ${price} = ${value}")

print(f"\nTotal Investment Value: ${total_value}")

# Save portfolio to a file
with open("portfolio.txt", "w") as f:
    f.write("Stock Portfolio\n")
    for stock, qty in portfolio.items():
        f.write(f"{stock} : {qty} x ${stock_prices[stock]} = ${stock_prices[stock]*qty}\n")
    f.write(f"\nTotal Investment: ${total_value}\n")

print("Portfolio saved to portfolio.txt")
