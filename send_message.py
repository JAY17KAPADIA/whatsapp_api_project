import os
from twilio.rest import Client
from dotenv import load_dotenv

# -----------------------------
# Load .env
# -----------------------------
load_dotenv()

# Twilio credentials from .env
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

# Initialize Twilio client
client = Client(account_sid, auth_token)

# -----------------------------
# Configuration: Choose SMS or WhatsApp
# -----------------------------
# Type: "sms" or "whatsapp"
MESSAGE_TYPE = "whatsapp"  

# Recipient number
TO_NUMBER = "+917779081914"       # Replace with your number
# Twilio number
TWILIO_SMS_NUMBER = "+19852431143"      # For SMS
TWILIO_WHATSAPP_NUMBER = "whatsapp:+14155238886"  # Sandbox WhatsApp

# Message content
MESSAGE_BODY = "Hello! This is a test message from Twilio. "

# -----------------------------
# Send message
# -----------------------------
if MESSAGE_TYPE.lower() == "sms":
    message = client.messages.create(
        body=MESSAGE_BODY,
        from_=TWILIO_SMS_NUMBER,
        to=TO_NUMBER
    )
    print(f"SMS sent! SID: {message.sid}")

elif MESSAGE_TYPE.lower() == "whatsapp":
    message = client.messages.create(
        body=MESSAGE_BODY,
        from_=TWILIO_WHATSAPP_NUMBER,
        to=f"whatsapp:{TO_NUMBER}"
    )
    print(f"WhatsApp message sent! SID: {message.sid}")

else:
    print("Invalid MESSAGE_TYPE! Use 'sms' or 'whatsapp'.")
