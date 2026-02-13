def validate_side(side):
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    return side


def validate_order_type(order_type):
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")
    return order_type


def validate_quantity(quantity):
    try:
        q = float(quantity)
    except ValueError:
        raise ValueError("Quantity must be a number")

    if q <= 0:
        raise ValueError("Quantity must be greater than 0")

    return q


def validate_price(price, order_type):
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders")

        try:
            p = float(price)
        except ValueError:
            raise ValueError("Price must be a number")

        if p <= 0:
            raise ValueError("Price must be greater than 0")

        return p

    return None
