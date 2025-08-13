import requests
import time

# Your Telegram bot details
TELEGRAM_TOKEN = '7199940538:AAFZmfUHK1JqLucIOWRrtjxnvlIw7oBVhKo'
CHAT_ID = '668548663'

# Price threshold to send alert (in USD)
PRICE_THRESHOLD = 30000  # change as you like

def get_current_price():
    url = 'https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd'
    response = requests.get(url)
    data = response.json()
    print("API response:", data)
    return data['bitcoin']['usd']

def send_telegram_message(message):
    url = f'https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage'
    params = {'chat_id': CHAT_ID, 'text': message}
    requests.get(url, params=params)

def main():
    last_alerted = False
    while True:
        try:
            price = get_current_price()
            print(f"Current BTC price: ${price}")

            if price >= PRICE_THRESHOLD and not last_alerted:
                send_telegram_message(f"🚨 Bitcoin price alert! Price has reached ${price}")
                last_alerted = True
            elif price < PRICE_THRESHOLD:
                last_alerted = False

        except Exception as e:
            print(f"Error: {e}")

        time.sleep(60)  # wait 60 seconds before checking again

if __name__ == "__main__":
    main()
