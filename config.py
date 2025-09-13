import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")

TRADE_SYMBOL = os.getenv("TRADE_SYMBOL")
TRADE_EXCHANGE = os.getenv("TRADE_EXCHANGE")
TRADE_QUANTITY = int(os.getenv("TRADE_QUANTITY", 1))
TRADE_PRODUCT = os.getenv("TRADE_PRODUCT")
TRADE_ORDER_TYPE = os.getenv("TRADE_ORDER_TYPE")
TRADE_TRANSACTION_TYPE = os.getenv("TRADE_TRANSACTION_TYPE")
TRADE_VALIDITY = os.getenv("TRADE_VALIDITY")
