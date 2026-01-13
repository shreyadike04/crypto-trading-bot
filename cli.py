from bot import BasicBot
from config import API_KEY, API_SECRET
from binance.enums import *

def main():
    bot = BasicBot(API_KEY, API_SECRET)

    print("\n--- Binance Futures Testnet Trading Bot ---")
    symbol = input("Enter symbol (e.g. BTCUSDT): ").upper()
    side = input("Buy or Sell (BUY/SELL): ").upper()
    order_type = input("Order Type (MARKET/LIMIT/STOP): ").upper()
    quantity = float(input("Quantity: "))

    if order_type == "MARKET":
        result = bot.place_market_order(symbol, side, quantity)

    elif order_type == "LIMIT":
        price = float(input("Limit Price: "))
        result = bot.place_limit_order(symbol, side, quantity, price)

    elif order_type == "STOP":
        stop_price = float(input("Stop Price: "))
        limit_price = float(input("Limit Price: "))
        result = bot.place_stop_limit_order(
            symbol, side, quantity, stop_price, limit_price
        )

    else:
        print("Invalid order type")
        return

    if result:
        print("\n✅ Order Placed Successfully")
        print(result)
    else:
        print("\n❌ Order Failed")

if __name__ == "__main__":
    main()
