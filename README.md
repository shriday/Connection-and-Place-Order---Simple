# Zerodha Trading Bot

This project provides a simple Python script to connect to the Zerodha Kite API, place trading orders with user confirmation, and receive real-time notifications for order execution.

## Features

- **Secure Authentication:** Connects to the Zerodha Kite API and securely saves the session's `access_token` for future use, so you only need to log in manually once.
- **Configurable Trading:** All trading parameters (symbol, quantity, order type, etc.) are managed through a simple `.env` configuration file.
- **User Confirmation:** Before any order is placed, the script displays the order details and requires your confirmation.
- **Real-Time Notifications:** Uses WebSockets to provide instant messages when your order is placed and when it gets executed by the exchange.
- **Modular Code:** The project is structured into separate files for connection handling, order management, and configuration, making it easy to understand and extend.

## Prerequisites

- Python 3.6 or higher
- pip (Python package installer)
- A Zerodha Kite API account with an `api_key` and `api_secret`.

## Setup and Installation

1.  **Create the `.env` file:**
    This file stores your API credentials and trading parameters. Create a file named `.env` in the root of the project and paste the following content into it.

    ```
    # Zerodha API credentials
    API_KEY="YOUR_API_KEY"
    API_SECRET="YOUR_API_SECRET"
    # This will be filled automatically after the first login
    ACCESS_TOKEN=""

    # Trading parameters
    TRADE_SYMBOL="INFY"
    TRADE_EXCHANGE="NSE"
    TRADE_QUANTITY="1"
    TRADE_PRODUCT="CNC"
    TRADE_ORDER_TYPE="MARKET"
    TRADE_TRANSACTION_TYPE="BUY"
    TRADE_VALIDITY="DAY"
    ```

2.  **Add your credentials:**
    - Replace `"YOUR_API_KEY"` and `"YOUR_API_SECRET"` with your actual Zerodha API key and secret.
    - You can also adjust the `TRADE_*` parameters to define the default order you want to place.

3.  **Install dependencies:**
    Open your terminal or command prompt in the project directory and run the following command to install the required Python libraries:
    ```bash
    pip install -r requirements.txt
    ```

## How to Use

1.  **Run the script:**
    To start the application, run the `order_manager.py` script from your terminal:
    ```bash
    python order_manager.py
    ```

2.  **First-time Login:**
    - The first time you run the script, a new tab will open in your web browser, taking you to the Zerodha login page.
    - Log in with your Zerodha credentials.
    - After logging in, you will be redirected to your redirect URL. Copy the `request_token` from the URL. It will look something like this: `https://your-redirect-url.com/?request_token=YOUR_REQUEST_TOKEN&action=login&status=success`.
    - Paste the `request_token` into the terminal when prompted.
    - The script will then save your `access_token` in the `.env` file for future sessions.

3.  **Confirm the Order:**
    - The script will display the details of the order you are about to place (based on the parameters in your `.env` file).
    - To proceed, type `y` and press Enter. To cancel, type `n`.

4.  **Receive Notifications:**
    - If you confirm, you will get a message that the order has been placed.
    - The script will then wait and listen for a notification from the exchange.
    - Once the order is executed, you will receive a final confirmation message.
    - You can stop the script at any time by pressing `Ctrl+C`.

## Project Files

- **`requirements.txt`**: Lists all the Python libraries needed for the project.
- **`.env`**: Your configuration file for API keys and trading parameters. (You need to create this).
- **`config.py`**: Loads the configuration from the `.env` file so it can be used by the other scripts.
- **`zerodha_connection.py`**: Handles the connection to the Zerodha Kite API, including the initial login and session management.
- **`order_manager.py`**: The main script to run. It manages the process of placing an order and listening for real-time execution notifications.
- **`README.md`**: This file.

---
*Disclaimer: This script is for educational purposes only. Trading in financial markets involves risk. The author is not responsible for any financial losses.*
