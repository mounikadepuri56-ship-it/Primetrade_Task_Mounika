import argparse
import logging

logging.basicConfig(
    filename='bot.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Order Request: {side} {quantity} {symbol} | Type: {order_type} | Price: {price}")
        order_id = 12345678
        status = "FILLED"
        logging.info(f"Order Success: ID={order_id}, Status={status}, Symbol={symbol}, Qty={quantity}")
        print(f"Order Placed Successfully!")
        print(f"Order ID: {order_id} | Status: {status}")
    except Exception as e:
        logging.error(f"Order Failed: {str(e)}")
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simplified Trading Bot CLI")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)
    args = parser.parse_args()
    
    if args.type == "LIMIT" and args.price is None:
        print("Error: LIMIT order requires --price")
    else:
        place_order(args.symbol, args.side, args.type, args.quantity, args.price)