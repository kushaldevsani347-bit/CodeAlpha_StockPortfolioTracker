# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0

print("=" * 45)
print("      STOCK PORTFOLIO TRACKER")
print("=" * 45)

while True:
    stock = input("\nEnter Stock Name (or type 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available.")
        continue

    quantity = int(input("Enter Quantity: "))

    investment = stock_prices[stock] * quantity
    total_investment += investment

    print(f"{stock} Investment = ${investment}")

print("\n" + "=" * 45)
print(f"Total Investment Value = ${total_investment}")
print("=" * 45)

# Save result in a text file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("========================\n")
    file.write(f"Total Investment = ${total_investment}")

print("\nPortfolio saved successfully in portfolio.txt")