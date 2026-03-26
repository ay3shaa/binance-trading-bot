import argparse
from bot.orders import place_order
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price, validate_stop_price
from bot.logging_config import setup_logging

def main():
    setup_logging()
    parser = argparse.ArgumentParser(description = "Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="e.g., BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET, LIMIT or STOP")
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float, help="Required for LIMIT")
    parser.add_argument("--stop_price", type=float, help="Required for STOP orders")

    args = parser.parse_args()

    try:
        # Validations
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        validate_price(order_type, args.price)
        validate_stop_price(order_type, args.stop_price)
            
        # Order Summary
        print("\nOrder Summary:")
        print(f"Symbol    : {symbol}")
        print(f"Side      : {side}")
        print(f"Order Type: {order_type}")
        print(f"Quantity  : {quantity}")
        if order_type == 'LIMIT':
            print(f"Price : {args.price}")
        if args.stop_price:
            print(f"Stop Price: {args.stop_price}")    

        # Place Order
        order = place_order(
            symbol=symbol, 
            side=side, 
            order_type=order_type, 
            quantity=quantity, 
            price=args.price
            )   

        # Output
        print("\nOrder Placed Successfully!") 
        print(f"Order ID         : {order.get('orderId')}")
        print(f"Status           : {order.get('status')}")
        print(f"Executed Quantity: {order.get('executedQty')}")
        if order_type == "MARKET":
            print(f"Avg Price    : {order.get('avgPrice')}")

        elif order_type == "LIMIT":
            print(f"Limit Price      : {args.price}")

        elif order_type == "STOP":
            print(f"Stop Price       : {args.stop_price}")

    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()


            
       
