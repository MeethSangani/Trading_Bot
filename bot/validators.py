def validate_symbol(symbol: str) -> str:
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a valid string (e.g., BTCUSDT)")
    symbol = symbol.upper()
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT")
    return symbol

def validate_side(side: str) -> str:
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be either BUY or SELL")
    return side

def validate_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT", "STOP_MARKET"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_MARKET")
    return order_type

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    return quantity

def validate_price(price: float, order_type: str) -> float:
    if order_type.upper() == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Price must be provided and greater than 0 for LIMIT orders")
    return price

def validate_stop_price(stop_price: float, order_type: str) -> float:
    if order_type.upper() == "STOP_MARKET":
        if stop_price is None or stop_price <= 0:
            raise ValueError("Stop price must be provided and greater than 0 for STOP_MARKET orders")
    return stop_price
