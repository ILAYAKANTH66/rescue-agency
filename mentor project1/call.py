import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
to_number = os.getenv("TWILIO_TO")
from_number = os.getenv("TWILIO_FROM")

if not all([account_sid, auth_token, to_number, from_number]):
    raise ValueError("Missing environment variables")

client = Client(account_sid, auth_token)

call = client.calls.create(
    twiml='<Response><Say>Hello, this is a test call</Say></Response>',
    to=to_number,
    from_=from_number
)

print("Call SID:", call.sid)