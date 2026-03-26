def validate_symbol(symbol):
    symbol = symbol.upper()
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT")
    
    if len(symbol) < 6:
        raise ValueError("Invalid symbol format")
    
    return symbol

def validate_side(side):
    side = side.upper()
    if side not in ['BUY','SELL']:
        raise ValueError("side must be BUY or SELL")
    return side

def validate_order_type(order_type):
    order_type = order_type.upper()
    if order_type not in ['MARKET','LIMIT','STOP']:
        raise ValueError("Order Type must be MARKET, LIMIT, or STOP")
    return order_type

def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    
    if quantity < 0.001:
        raise ValueError("Quantity must be at least 0.001")
    
    return quantity

def validate_price(order_type, price):
    if order_type == 'LIMIT':
        if price is None:
            raise ValueError("Price must be provided for LIMIT orders")
        if price <= 0:
            raise ValueError("Price must be greater than 0")

def validate_stop_price(order_type, stop_price):
    if order_type == "STOP" and stop_price is None:
        raise ValueError("STOP order requires --stop_price")