stock_prices = {
    "AAPL": 189,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420
}

total = 0

stocks = int(input("How many stocks do you want to buy? "))

for i in range(stocks):

    name = input("Enter stock name: ").upper()
    qty = int(input("Enter quantity: "))

    if name in stock_prices:

        price = stock_prices[name]
        amount = price * qty

        total = total + amount

        print("Stock Name:", name)
        print("Stock Price:", price)
        print("Quantity:", qty)
        print("Total Price:", amount)

    else:
        print("Stock is not available")

print("Total Investment =", total)

file = open("portfolio.txt", "w")
file.write("Total Investment = " + str(total))
file.close()

print("Portfolio saved in file")