import logging
import time
from zerodha_connection import get_kite_connect_instance
import config
from kiteconnect import KiteConnect, KiteTicker

# Setup logging
logging.basicConfig(level=logging.INFO)

# --- WebSocket Callbacks ---
# Global variable to hold the order ID we are tracking
tracked_order_id = None

def on_order_update(ws, data):
    """Callback for order updates."""
    global tracked_order_id
    order_id = data.get("order_id")
    status = data.get("status")

    logging.info(f"Order update received: {data}")

    if order_id == tracked_order_id:
        if status == "COMPLETE":
            print(f"\nMessage: Order {order_id} has been executed successfully!")
            ws.stop()  # Stop the websocket connection
        elif status in ["REJECTED", "CANCELLED"]:
            print(f"\nMessage: Order {order_id} was {status.lower()}.")
            ws.stop()

def on_connect(ws, response):
    """Callback on successful connect."""
    logging.info("WebSocket connected and listening for order updates.")

def on_close(ws, code, reason):
    """On connection close stop the event loop."""
    logging.info(f"WebSocket connection closed. Code: {code}, Reason: {reason}")

def on_error(ws, code, reason):
    """On connection error."""
    logging.error(f"WebSocket error. Code: {code}, Reason: {reason}")


def place_order_with_confirmation(kite: KiteConnect):
    """
    Displays order details from the config file, asks for user confirmation,
    and places the order if confirmed.

    Args:
        kite: An authenticated KiteConnect instance.
    """
    if not kite:
        logging.error("Kite connect instance is not valid. Cannot place order.")
        return None

    try:
        # Define order parameters from the config file
        order_params = {
            "tradingsymbol": config.TRADE_SYMBOL,
            "exchange": config.TRADE_EXCHANGE,
            "transaction_type": kite.TRANSACTION_TYPE_BUY if config.TRADE_TRANSACTION_TYPE.upper() == "BUY" else kite.TRANSACTION_TYPE_SELL,
            "quantity": config.TRADE_QUANTITY,
            "order_type": kite.ORDER_TYPE_MARKET if config.TRADE_ORDER_TYPE.upper() == "MARKET" else kite.ORDER_TYPE_LIMIT,
            "product": kite.PRODUCT_CNC if config.TRADE_PRODUCT.upper() == "CNC" else kite.PRODUCT_MIS,
            "validity": kite.VALIDITY_DAY if config.TRADE_VALIDITY.upper() == "DAY" else kite.VALIDITY_IOC
        }

        # Display order details for confirmation
        print("\n--- Order Confirmation ---")
        print(f"Symbol:         {order_params['tradingsymbol']}")
        print(f"Exchange:       {order_params['exchange']}")
        print(f"Transaction:    {config.TRADE_TRANSACTION_TYPE.upper()}")
        print(f"Quantity:       {order_params['quantity']}")
        print(f"Order Type:     {config.TRADE_ORDER_TYPE.upper()}")
        print(f"Product:        {order_params['product']}")
        print("--------------------------")

        confirm = input("Do you want to place this order? (y/n): ").lower().strip()

        if confirm == 'y':
            logging.info("Placing order...")
            order_id = kite.place_order(variety=kite.VARIETY_REGULAR, **order_params)
            logging.info(f"Order placed successfully! Order ID: {order_id}")
            print(f"Message: Your order has been placed. The Order ID is {order_id}.")
            return order_id
        else:
            logging.info("Order placement cancelled by user.")
            print("Message: You have cancelled the order placement.")
            return None

    except Exception as e:
        logging.error(f"Order placement failed: {e}", exc_info=True)
        print(f"Message: There was an error placing your order: {e}")
        return None

if __name__ == "__main__":
    logging.info("Connecting to Zerodha to place an order...")
    kite_instance = get_kite_connect_instance()

    if kite_instance:
        order_id = place_order_with_confirmation(kite_instance)

        if order_id:
            tracked_order_id = order_id

            # --- Start WebSocket Ticker for Notifications ---
            api_key = config.API_KEY
            access_token = kite_instance.access_token

            kws = KiteTicker(api_key, access_token)

            kws.on_order_update = on_order_update
            kws.on_connect = on_connect
            kws.on_close = on_close
            kws.on_error = on_error

            logging.info("Starting WebSocket to listen for order execution...")
            kws.connect(threaded=True)

            # Wait for the connection to be established
            while not kws.is_connected():
                time.sleep(1)

            print("\nListening for order execution status. Press Ctrl+C to exit.")

            try:
                # Keep the main thread alive to listen for updates
                while kws.is_connected():
                    time.sleep(1)
            except KeyboardInterrupt:
                logging.info("Exiting...")
            finally:
                if kws.is_connected():
                    kws.close()
    else:
        logging.error("Could not establish connection. Order not placed.")
