from binance import Client
from binance.enums import *
from logger import logger

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret)

        if testnet:
            self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logger.info("Bot initialized")

    def place_market_order(self, symbol, side, quantity):
        try:
            logger.info(f"Placing MARKET order: {symbol} {side} {quantity}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_MARKET,
                quantity=quantity
            )
            logger.info(order)
            return order
        except Exception as e:
            logger.error(str(e))
            return None

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            logger.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_LIMIT,
                timeInForce=TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=price
            )
            logger.info(order)
            return order
        except Exception as e:
            logger.error(str(e))
            return None

    # BONUS: Stop-Limit Order
    def place_stop_limit_order(self, symbol, side, quantity, stop_price, limit_price):
        try:
            logger.info("Placing STOP-LIMIT order")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_STOP,
                quantity=quantity,
                stopPrice=stop_price,
                price=limit_price,
                timeInForce=TIME_IN_FORCE_GTC
            )
            logger.info(order)
            return order
        except Exception as e:
            logger.error(str(e))
            return None
