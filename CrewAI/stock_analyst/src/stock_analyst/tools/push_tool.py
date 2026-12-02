import os
import requests
from crewai.tools import tool


pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")
pushover_url = "https://api.pushover.net/1/messages.json"

def notify(message):

    print(f"Sending: {message}")

    payload = {
        "user": pushover_user,
        "token": pushover_token,
        "message": message
    }

    result = requests.post(
        pushover_url,
        data = payload
    )

    return result

@tool("Send push notification")
def notify_tool(message: str) -> str:
    """
    Use this tool to send a push notification to the user.
    Args:
        message: The message to be sent as a push notification to the user.
    Returns:
        A string indicating the status of the push notification.
    """
    result = notify(message)
    return f"Notification send via API, Status Code: {result}"
