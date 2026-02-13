import logging
import random
import time
from datetime import datetime


def place_order(client, symbol, side, order_type, quantity, price=None, mock=True):
    logging.info(f"Placing order: {symbol} {side} {order_type} {quantity} {price}")

    if mock:
        time.sleep(1)

        fake_order = {
            "orderId": random.randint(10000000, 99999999),
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "status": "FILLED" if order_type == "MARKET" else "NEW",
            "executedQty": quantity if order_type == "MARKET" else 0,
            "avgPrice": price if price else round(random.uniform(30000, 70000), 2),
            "transactTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        logging.info(f"Mock Order Response: {fake_order}")
        return fake_order

    else:
        raise NotImplementedError("Real API mode not implemented.")
