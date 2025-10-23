stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130,
    "MSFT": 320
}
print("="*50)
print("Welcome to Stock Portfolio Tracker!")
print("="*50)
print("Available stocks:", ", ".join(stock_prices.keys()))
print()   
while True:
    try:
        num_stocks = int(input("How many different stocks do you want to track? "))
        if num_stocks <= 0:
            print("Please enter a positive number.")
            continue
        break
    except ValueError:
        print("Invalid input. Please enter an integer.")
portfolio = {}
for i in range(1, num_stocks + 1):
    stock = input(f"Enter stock symbol #{i}: ").strip().upper()
    if stock not in stock_prices:
        print(f"{stock} not found in our list. Skipping this entry.")
        continue   
    while True:
        try:
            qty = int(input(f"How many shares of {stock} do you own? "))
            if qty < 0:
                print("Quantity cannot be negative. Try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")
    portfolio[stock] = qty
print("\n" + "="*50)
print("              Your Portfolio Summary")
print("="*50)
total_value = 0
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    print(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${value}")
    total_value += value
print("-"*50)
print(f"Total Investment Value: ${total_value}")
print("="*50)
save_choice = input("Do you want to save this portfolio to a file? (yes/no): ").strip().lower()
if save_choice in ["yes", "y"]:
    with open("portfolio.txt", "w") as file:
        file.write("Your Portfolio Summary\n")
        file.write("="*50 + "\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${stock_prices[stock]*qty}\n")
        file.write("-"*50 + "\n")
        file.write(f"Total Investment Value: ${total_value}\n")
        file.write("="*50 + "\n")
    print("Portfolio saved successfully to 'portfolio.txt'!")

print("\nThank you for using the Stock Portfolio Tracker!")
