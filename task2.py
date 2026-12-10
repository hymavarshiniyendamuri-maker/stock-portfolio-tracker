
import csv

# Stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = []
total_investment = 0

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable Stocks:")
for stock, price in stocks.items():
    print(stock, ":", "$", price)

while True:
    stock_name = input("\nEnter stock name (or DONE to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stocks:
        print("Invalid stock name! Try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be positive.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    price = stocks[stock_name]
    investment = price * quantity

    portfolio.append([stock_name, price, quantity, investment])

    total_investment += investment

    print("Stock added successfully!")
    print("Investment:", investment)

print("\n========== PORTFOLIO SUMMARY ==========")

print("{:<10} {:<10} {:<10} {:<15}".format(
    "Stock", "Price", "Quantity", "Investment"
))

for item in portfolio:
    print("{:<10} {:<10} {:<10} {:<15}".format(
        item[0], item[1], item[2], item[3]
    ))

print("\nTotal Investment: $", total_investment)

# Save portfolio to CSV file
with open("portfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Stock", "Price", "Quantity", "Investment"])
    writer.writerows(portfolio)

    writer.writerow(["", "", "Total", total_investment])

print("\nPortfolio saved successfully in portfolio.csv")
