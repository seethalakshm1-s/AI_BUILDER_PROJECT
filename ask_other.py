
import os
import sys
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key and model
key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

# Check API key
if not key:
    sys.exit("Error: GEMINI_API_KEY not found in .env file.")

# Gemini API URL
url = "https://generativelanguage.googleapis.com/v1beta/interactions"

# User question
question = "Explain what an API is to a college student in two sentences."

try:
    # Send request to Gemini
    reply = requests.post(
        url,
        headers={
            "x-goog-api-key": key,
            "Content-Type": "application/json"
        },
        json={
            "model": model,
            "input": question,
            "store": False
        },
        timeout=60
    )

    # Display status
    print("Status:", reply.status_code)

    # Check errors
    if reply.status_code != 200:
        print("Error details:", reply.text)
        sys.exit(1)

    # Extract AI response
    data = reply.json()

    for step in data.get("steps", []):
        if step.get("type") == "model_output":
            for item in step.get("content", []):
                if item.get("type") == "text":
                    print(item.get("text", ""))

except requests.exceptions.Timeout:
    print("Error: Request timed out.")

except requests.exceptions.RequestException as e:
    print("Connection error:", e)

except ValueError:
    print("Error: Could not read JSON response.")
