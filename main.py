import os
import time
from datetime import datetime
from twilio.rest import Client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Twilio credentials from .env
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
twilio_number = os.getenv("TWILIO_NUMBER")

# Twilio client
client = Client(account_sid, auth_token)

# Function to send a message
def send_whatsapp_message(recipient_number, message_body):
    try:
        message = client.messages.create(
            from_=twilio_number,
            body=message_body,
            to=f"whatsapp:{recipient_number}"
        )
        print(f"Message sent to {recipient_number}: {message.sid}")
    except Exception as e:
        print(f"Error sending message to {recipient_number}: {e}")

# User input
name = input("Enter the recipient's name: ")
recipient_number = input("Enter the recipient's WhatsApp phone number (e.g., +1234567890): ")
message_body = input(f"Enter the message body for {name}: ")
date_str = input("Enter the scheduled date and time for the message (YYYY-MM-DD HH:MM): ")

# Datetime conversion
schedule_datetime = datetime.strptime(date_str, "%Y-%m-%d %H:%M")
current_datetime = datetime.now()

# Calculate delay
delay_seconds = (schedule_datetime - current_datetime).total_seconds()

if delay_seconds > 0:
    print("Future time specified. Waiting until scheduled time...")
    time.sleep(delay_seconds)
    send_whatsapp_message(recipient_number, message_body)
    print(f"Message sent to {name} at {schedule_datetime.strftime('%Y-%m-%d %H:%M')}")
else:
    print("Past time specified. Sending message immediately...")
    send_whatsapp_message(recipient_number, message_body)
