import logging
import webbrowser
from kiteconnect import KiteConnect
import config

# Setup logging
logging.basicConfig(level=logging.INFO)

def update_access_token_in_env(new_token):
    """Updates the ACCESS_TOKEN in the .env file."""
    env_file = '.env'
    lines = []
    token_found = False
    try:
        with open(env_file, 'r') as f:
            lines = f.readlines()

        with open(env_file, 'w') as f:
            for i, line in enumerate(lines):
                if line.startswith('ACCESS_TOKEN='):
                    lines[i] = f'ACCESS_TOKEN="{new_token}"\n'
                    token_found = True
                    break
            if not token_found:
                lines.append(f'\nACCESS_TOKEN="{new_token}"\n')
            f.writelines(lines)
        logging.info("ACCESS_TOKEN updated in .env file.")
    except FileNotFoundError:
        logging.error(".env file not found. Cannot update access token.")
    except Exception as e:
        logging.error(f"Error updating .env file: {e}")


def get_kite_connect_instance():
    """Initializes and returns a KiteConnect instance."""
    kite = KiteConnect(api_key=config.API_KEY)

    # Check if access token is already available
    if config.ACCESS_TOKEN:
        try:
            kite.set_access_token(config.ACCESS_TOKEN)
            # Verify if the access token is still valid by fetching profile
            profile = kite.profile()
            logging.info(f"Successfully connected with existing access token for user: {profile.get('user_id', 'N/A')}")
            return kite
        except Exception as e:
            logging.warning(f"Failed to connect with existing access token: {e}. Initiating new login.")
            # Clear the invalid access token
            update_access_token_in_env("")

    # --- New Login Flow ---
    try:
        login_url = kite.login_url()
        logging.info(f"Please login to Zerodha using this URL: {login_url}")

        try:
            webbrowser.open(login_url)
        except webbrowser.Error:
            logging.warning("Could not open URL in browser. Please copy and paste it manually.")

        request_token = input("Enter the request_token from the redirect URL: ")

        if not request_token:
            logging.error("Request token is empty. Aborting.")
            return None

        data = kite.generate_session(request_token, api_secret=config.API_SECRET)
        access_token = data["access_token"]
        kite.set_access_token(access_token)

        # Save the new access token to the .env file
        update_access_token_in_env(access_token)

        logging.info("Login successful! Access token has been saved for future use.")
        profile = kite.profile()
        logging.info(f"Connected for user: {profile.get('user_id', 'N/A')}")
        return kite
    except Exception as e:
        logging.error(f"Authentication failed: {e}")
        return None

if __name__ == "__main__":
    logging.info("Attempting to establish Zerodha connection...")
    # To run this script, you need to have your API_KEY and API_SECRET in the .env file.
    # The first time you run it, it will open a browser for you to log in.
    # After a successful login, it will save the access token for future use.
    kite_instance = get_kite_connect_instance()

    if kite_instance:
        logging.info("Zerodha connection established successfully.")
        # You can now use the 'kite_instance' to place orders, get positions, etc.
    else:
        logging.error("Failed to establish Zerodha connection. Please check your credentials and try again.")
