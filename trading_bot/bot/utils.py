import logging

logger = logging.getLogger("bot")
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler("trades.log")
formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
file_handler.setFormatter(formatter)

if not logger.handlers:
    logger.addHandler(file_handler)


def check_inputs(side, order_type, qty, price):
    if order_type not in ["MARKET", "LIMIT", "STOP"]:
        raise ValueError("type must be MARKET, LIMIT or STOP")
    
    if side not in ["BUY", "SELL"]:
        raise ValueError("side must be BUY or SELL")
    
    if qty <= 0:
        raise ValueError("quantity must be > 0")

    if order_type == "LIMIT" and (price is None or price <= 0):
        raise ValueError("LIMIT order needs valid price")