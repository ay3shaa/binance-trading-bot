import logging
from bot.client import get_client

# Mock function for testing without actual API calls
def mock_order_response(symbol, side, order_type, quantity, price=None):
    return {
        "orderId": 123456789,
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "status": "FILLED",
        "executedQty": quantity,
        "avgPrice": price if price else "market_price_simulated"
    }

def place_order(symbol, side, order_type, quantity, price=None):
    client = get_client()
    try:
        logging.info(
            f"Placing order → Symbol={symbol}, Side={side}, Type={order_type}, Qty={quantity}, Price={price}"
        )
        
        

        if order_type == 'MARKET':
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                order_type='MARKET',
                quantity=quantity
            )
        elif order_type == 'LIMIT':
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                order_type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce='GTC'
            )
        elif order_type == "STOP":
            order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="STOP_MARKET",
            stopPrice=price,   # trigger price
            quantity=quantity
    )    

        # Log the order details
        logging.info(f"Order placed: {order}")
        return        

    except Exception as e:
        logging.error(f"API failed → {str(e)}")
        logging.info("Switching to MOCK mode")

        return mock_order_response(symbol, side, order_type, quantity, price)  