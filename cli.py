import argparse
import logging

from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import setup_logging


def main():
    setup_logging()

    parser = argparse.ArgumentParser(
        description="Crypto Trading Bot (Mock Mode Default)"
    )

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", required=False, help="Price (required for LIMIT)")
    
    # Real mode optional — mock is default
    parser.add_argument("--real", action="store_true", help="Run in real API mode")

    args = parser.parse_args()

    try:
        symbol = args.symbol.upper()
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        print("\n===== ORDER REQUEST =====")
        print(f"Symbol      : {symbol}")
        print(f"Side        : {side}")
        print(f"Type        : {order_type}")
        print(f"Quantity    : {quantity}")
        if price:
            print(f"Price       : {price}")
        print(f"Mock Mode   : {not args.real}")

        order = place_order(
            client=None,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            mock=not args.real   # mock is default
        )

        print("\n===== ORDER RESPONSE =====")
        print(f"Order ID        : {order.get('orderId')}")
        print(f"Status          : {order.get('status')}")
        print(f"Executed Qty    : {order.get('executedQty')}")
        print(f"Average Price   : {order.get('avgPrice')}")
        print(f"Timestamp       : {order.get('transactTime')}")

        print("\n✅ Order processed successfully!")

        logging.info("Order completed successfully.")

    except Exception as e:
        print(f"\n❌ Error: {e}")
        logging.error(f"Error occurred: {e}")


if __name__ == "__main__":
    main()
