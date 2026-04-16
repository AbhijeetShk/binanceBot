from binance.client import Client

BASE_URL = "https://testnet.binancefuture.com"

class BinanceClient:
    def __init__(self, key, secret):
        self.client = Client(key, secret)
        self.client.FUTURES_URL = BASE_URL

    def order(self, params):
        return self.client.futures_create_order(**params)