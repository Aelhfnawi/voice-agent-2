
import os
import sys
from dotenv import load_dotenv
from livekit import api

load_dotenv()

API_KEY = os.getenv("LIVEKIT_API_KEY")
API_SECRET = os.getenv("LIVEKIT_API_SECRET")

if not API_KEY or not API_SECRET:
    print("Error: credentials not found in .env")
    sys.exit(1)

token = api.AccessToken(API_KEY, API_SECRET) \
    .with_identity("user-demo") \
    .with_name("Demo User") \
    .with_grants(api.VideoGrants(
        room_join=True,
        room="demo-room",
        can_publish=True,
        can_subscribe=True
    )) \
    .to_jwt()

print("\nHere is your generated token:\n")
print(token)
print("\nCopy this token into App.jsx!")
