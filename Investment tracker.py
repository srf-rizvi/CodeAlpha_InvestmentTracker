# Step 1: Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130
}

# Step 2: Ask user what stocks they own
portfolio = {}

while True:
    stock = input("Enter stock symbol (or type 'done' to finish): ").upper()
    if stock == 'DONE':
        break
    if stock in stock_prices:
        quantity = int(input(f"How many shares of {stock}? "))
        portfolio[stock] = quantity
    else:
        print("Stock not found in price list. Try again.")

# Step 3: Calculate total investment
total = 0

print("\nYour Portfolio Summary:\n")
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity
    print(f"{stock}: {quantity} shares x ${price} = ${value}")
    total += value

print(f"\nTotal Investment: ${total}")

# Step 4: Optional - Save to file
save = input("Do you want to save this to a file? (yes/no): ").lower()
if save == "yes":
    with open("portfolio.txt", "w") as file:
        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            value = price * quantity
            file.write(f"{stock}: {quantity} shares x ${price} = ${value}\n")
        file.write(f"\nTotal Investment: ${total}")
    print("Saved to portfolio.txt!")
