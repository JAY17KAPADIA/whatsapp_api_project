import os
import requests
from dotenv import load_dotenv

# .env file load karein
load_dotenv()

ACCESS_TOKEN = os.getenv("WHATSAPP_ACCESS_TOKEN")
PHONE_NUMBER_ID = os.getenv("WHATSAPP_PHONE_NUMBER_ID")

def send_my_custom_message(to_number, text):
    # API Version v22.0 (Latest)
    url = f"https://graph.facebook.com/v22.0/{PHONE_NUMBER_ID}/messages"

    payload = {
        "messaging_product": "whatsapp",
        "recipient_type": "individual",
        "to": to_number,
        "type": "text",
        "text": {
            "body": text
        }
    }

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    print(f"🚀 Sending custom message to {to_number}...")
    response = requests.post(url, json=payload, headers=headers)

    if response.status_code == 200:
        print("✅ Success! Message delivered to your WhatsApp.")
        print(response.json())
    else:
        print("❌ Error: Delivery failed")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")

if __name__ == "__main__":
    # Apna verified number yahan likhein
    my_number = "917779081914" 
    
    # Jo bhi message aap bhejenge, wo ab deliver hoga!
    my_custom_text = "Greetings! We’re happy to connect with you. Hope you have a productive day ahead!"
    
    send_my_custom_message(my_number, my_custom_text)